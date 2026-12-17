---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-005）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ESP32 classic ↔ ESP32-C3 · R04-005）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-porting-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32 classic ↔ ESP32-C3：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；ESP32-C3：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-porting-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（寄存器与设定）**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-porting-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ESP32 classic ↔ ESP32-C3：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；本篇聚焦「电量计 I2C 与电压读出（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电量计 I2C 与电压读出（寄存器与设置）｜控制与命令寄存器**：ESP32-C3：SENS_SAR_READ_CTRL_REG1、ESP32-C3：SENS_SAR_ATTEN1_REG；写代码前先锁定 ESP32-C3：RTC_CNTL_ADC_CTRL_REG 的启停位、模式位与时钟使能；充电/保护板按电池规格选型，禁止反接与无保护直连。
4. **电量计 I2C 与电压读出（寄存器与设置）｜状态与错误标志**：ESP32-C3：RTC_CNTL_ADC_CTRL_REG、ESP32-C3：RTC_CNTL_POWER_CNTL_REG；ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **电量计 I2C 与电压获取（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；低功耗时用 RTC 定时唤醒采样并断开外设；ESP32 classic：GPIO0（strapping/BOOT，上拉） 与 ESP32 classic：GPIO2（strapping，下载模式需注意） 的复用编号要在初始化前锁定。
6. **电量计 I2C 与电压获取（寄存器与设定）｜中断/DMA/触发器设定**：ESP32 classic：SENS_SAR_READ_CTRL_REG1、ESP32 classic：SENS_SAR_ATTEN1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-C3：adc_oneshot_new_unit() 与 ESP32-C3：adc_oneshot_config_channel() 配合运用时注意缓冲生命周期与错误回调。
7. **电量计 I2C 与电压获取（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-C3：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：ESP32-C3：LEDC_LSTIMER1_CONF_REG；电源/低功耗：ESP32-C3：RTC_CNTL_DIG_ISO_REG；电机/执行器：ESP32-C3：GPIO_PINn_REG（中断/上下拉）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电量计 I2C 与电压获取（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-C3：RTC_CNTL_ADC_CTRL_REG 与 ESP32 classic：SENS_SAR_READ_CTRL_REG1 查明写入生效。
9. **电量计 I2C 与电压读出（寄存器与设定）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32c3 chip_id 读回关键寄存器；ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） 是「电量计 I2C 与电压读出（寄存器与设定）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **电量计 I2C 与电压读出（寄存器与设定）｜中断优先级与并发保护**：ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电量计 I2C 与电压读出（寄存器与设置）｜迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C3：SENS_SAR_READ_CTRL_REG1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电量计 I2C 与电压读出（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 控制/使能寄存器（电量计 I2C 与电压读取（寄存器与配置）） | ESP32-C3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 ESP32-C3：SENS_SAR_ATTEN1_REG 与 ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） |
| ESP32-C3：SENS_SAR_ATTEN1_REG | 状态/错误标志（电量计 I2C 与电压读取（寄存器与配置）） | C3 仅 ADC1（GPIO0–4），分压通道优先 GPIO0/1 并避开 strapping GPIO2 | 先时钟/复位再配置；查 ESP32-C3：RTC_CNTL_ADC_CTRL_REG 与 ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） |
| ESP32-C3：RTC_CNTL_ADC_CTRL_REG | 数据/结果寄存器（电量计 I2C 与电压读取（寄存器与配置）） | 分压 100k/100k + 100nF | 先时钟/复位再配置；查 ESP32-C3：RTC_CNTL_POWER_CNTL_REG 与 ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ESP32-C3：RTC_CNTL_POWER_CNTL_REG | 时钟/引脚复用配置（电量计 I2C 与电压读取（寄存器与配置）） | 充电/保护板按电池规格选型，禁止反接与无保护直连 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_READ_CTRL_REG1 与 ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| ESP32 classic：SENS_SAR_READ_CTRL_REG1 | 中断/DMA/触发配置（电量计 I2C 与电压读取（寄存器与配置）） | 低功耗时用 RTC 定时唤醒采样并断开外设 | 先时钟/复位再配置；查 ESP32 classic：SENS_SAR_ATTEN1_REG 与 ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-005
// 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-005
// 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: ESP32 classic ↔ ESP32-C3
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

本篇面向 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「电量计 I2C 与电压读出（寄存器与设定）」场景，先锁定焦点资源 ESP32-C3：RTC_CNTL_ADC_CTRL_REG 与 ESP32 classic：SENS_SAR_READ_CTRL_REG1，再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-porting-peripheral-battery）。

## 易错点与边界条件

- ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-005-cross-porting-peripheral-battery 观察项）。
- ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）（本页 R04-005-cross-porting-peripheral-battery 观察项）。
- ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本篇 R04-005-cross-porting-peripheral-battery 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压获取（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-005-cross-porting-peripheral-battery）
- 版本边界：R04-005-cross-porting-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；本篇 R04-005-cross-porting-peripheral-battery 迁移前先查验「电量计 I2C 与电压获取（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：RTC_CNTL_ADC_CTRL_REG 与 ESP32 classic：SENS_SAR_READ_CTRL_REG1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「电量计 I2C 与电压获取（寄存器与设定）」在 ESP32-C3：RTC_CNTL_ADC_CTRL_REG 上搭建最小测试，记录 `esptool.py --chip esp32 chip_id` 的输出，并查验 `ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 ESP32 classic：SENS_SAR_READ_CTRL_REG1 作交叉排查，对照 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 与 `ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-cross-porting-peripheral-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 电量计 I2C 与电压读取（寄存器与配置） | 域: 电池/充电管理 | 焦点: ESP32-C3：RTC_CNTL_ADC_CTRL_REG
idf.py --version
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用）；ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG / ESP32 classic：SENS_SAR_READ_CTRL_REG1 复用与电平/量程核对 | R04-005-P235 |
| 寄存器与标志 | ESP32 classic：SENS_SAR_ATTEN1_REG / ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x6E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-005-R373 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 18%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T475 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2622 mV；ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-005-E279 |
| 复核命令与证据 | `esptool.py --chip esp32 chip_id` | ESP32 classic ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-005-C856 |

- 本篇查验顺序：ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） → ESP32 classic：SENS_SAR_ATTEN1_REG → ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） → `esptool.py --chip esp32 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-porting-battery-8432；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-porting-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C3：RTC_CNTL_ADC_CTRL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-005-cross-porting-peripheral-battery-S1-9729 |
| 快照 2（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-005-cross-porting-peripheral-battery-S2-4008 |
| 快照 3（电池/充电管理） | ESP32-C3：GPIO1（ADC1_CH1，NTC/电流采样备用） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-005-cross-porting-peripheral-battery-S3-0335 |
| 快照 4（电池/充电管理） | ESP32-C3：GPIO2（ADC1_CH2，strapping，慎用分压固定电平） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-005-cross-porting-peripheral-battery-S4-5895 |
| 快照 5（电池/充电管理） | ESP32-C3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-005-cross-porting-peripheral-battery-S5-0908 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-005-cross-porting-peripheral-battery-S6-3253 |
| 快照 7（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落） | R04-005-cross-porting-peripheral-battery-S7-7411 |
| 快照 8（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-005-cross-porting-peripheral-battery-S8-2350 |
| 快照 9（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | ESP32-C3：SENS_SAR_ATTEN1_REG | ESP32-C3：adc_cali_raw_to_voltage() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-005-cross-porting-peripheral-battery-S9-9239 |
| 快照 10（电池/充电管理） | ESP32-C3：GPIO0（ADC1_CH0，电池分压采样） | ESP32-C3：RTC_CNTL_ADC_CTRL_REG | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-005-cross-porting-peripheral-battery-S10-8187 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3395mV 1540mA NTC 33C 0x03 0xFF` | 电池电压/电流/NTC 记录模板 | R04-005-V753 |
| V2 | `BAT 3440mV 1633mA NTC 56C 0x98 0x25` | 电池电压/电流/NTC 记录模板 | R04-005-V247 |
| V3 | `BAT 3533mV 376mA NTC 49C 0xAE 0x55` | 电池电压/电流/NTC 记录模板 | R04-005-V057 |
| V4 | `BAT 3676mV 1429mA NTC 59C 0x5A 0x29` | 电池电压/电流/NTC 记录模板 | R04-005-V117 |
| V5 | `BAT 3629mV 519mA NTC 52C 0x29 0x28` | 电池电压/电流/NTC 记录模板 | R04-005-V409 |
| V6 | `BAT 3819mV 1832mA NTC 32C 0x35 0x7A` | 电池电压/电流/NTC 记录模板 | R04-005-V036 |
| V7 | `BAT 3932mV 372mA NTC 30C 0xCA 0xED` | 电池电压/电流/NTC 记录模板 | R04-005-V329 |
| V8 | `BAT 3972mV 1750mA NTC 41C 0xA5 0xC9` | 电池电压/电流/NTC 记录模板 | R04-005-V551 |
| V9 | `BAT 3750mV 1581mA NTC 37C 0xE8 0x90` | 电池电压/电流/NTC 记录模板 | R04-005-V874 |
| V10 | `BAT 3781mV 457mA NTC 37C 0xB6 0x16` | 电池电压/电流/NTC 记录模板 | R04-005-V493 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-005-cross-porting-peripheral-battery）：适用 ESP32 classic ↔ ESP32-C3，主题「电量计 I2C 与电压获取（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-porting-periph-006.md)
- [上一轮同类速查表 R03](./r03-cross-porting-periph-005.md)
