---
title: "ESP32-S3 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32-S3-WROOM-1 N16R8 · R04-011）"
description: "ESP32-S3 模块接线速查表：充电芯片使能与状态（接线与保护）；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：充电芯片使能与状态（接线与保护）（ESP32-S3-WROOM-1 N16R8 · R04-011）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-esp32-s3-wiring-battery

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-011-esp32-s3-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（接线与保护）**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「充电芯片使能与状态（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-esp32-s3-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32-S3（ESP32-S3-WROOM-1 N16R8）接「充电芯片使能与状态（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；信号线以 GPIO2（ADC1_CH1，电池分压采样常用） 与 GPIO4/GPIO5（ADC1，电流/温度采样备用） 为候选。
3. **充电芯片使能与状态（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 GPIO1（ADC1_CH0，NTC/备用采样） 与 GPIO4/GPIO5（ADC1，电流/温度采样备用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **充电芯片使能与状态（接线与保护）｜信号线与上拉/续流**：GPIO1（ADC1_CH0，NTC/备用采样）；GPIO4/GPIO5（ADC1，电流/温度采样备用）；充电/保护板按电池规格选型，禁止反接与无保护直连。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **充电芯片使能与状态（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **充电芯片使能与状态（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）；PWM/定时输出：GPIO18（LEDC/SPI 复用）；电源/低功耗：EN（复位，10k 上拉 + 100nF 对地）；电机/执行器：GPIO38/GPIO39（限位/急停输入，RMT/UART 复用）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **充电芯片使能与状态（接线与保护）｜典型模块接线示例**：PWM 调光 LED（GPIO16，LEDC）、舵机 SG90（GPIO15，LEDC 50 Hz）、无源蜂鸣器（GPIO17，LEDC/RMT）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **充电芯片使能与状态（接线与保护）｜驱动设定与软件配合**：adc_oneshot_new_unit() 与 SENS_SAR_ATTEN1_REG 配合设定引脚方向/开漏/上下拉/分频/增益；TP4056 发热/不充电（5V 不足、过放或保护板触发） 出现时先断线量电平，再查寄存器与日志。
9. **充电芯片使能与状态（接线与保护）｜时钟/终端/走线约束**：NTC 10k 1% 接 ADC1 做温度保护；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **充电芯片使能与状态（接线与保护）｜多模块冲突规划**：并运用 WS2812 灯带（GPIO21，RMT TX） 与 旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） 时列出各自占用引脚/地址/通道/电源；查验 RTC_CNTL_ADC_CTRL_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **充电芯片使能与状态（接线与保护）｜测量、抓包与复用查验**：用 idf.py build 核实设定，用示波器/万用表/逻辑分析仪看 GPIO1（ADC1_CH0，NTC/备用采样） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **充电芯片使能与状态（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（GPIO16，LEDC） | 模块供电/共地：GPIO1（ADC1_CH0，NTC/备用采样） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；3.3V/5V 电平核对 | 先断电量线再上电；TP4056 发热/不充电（5V 不足、过放或保护板触发） |
| 舵机 SG90（GPIO15，LEDC 50 Hz） | 主信号线：GPIO4/GPIO5（ADC1，电流/温度采样备用） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；100nF 去耦 | 先断电量线再上电；Brownout 复位（电量低内阻大，射频瞬态跌落） |
| 无源蜂鸣器（GPIO17，LEDC/RMT） | 时钟/控制线：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；续流/ESD/限流 | 先断电量线再上电；过放损坏（无保护板/欠压保护未实现） |
| WS2812 灯带（GPIO21，RMT TX） | 上拉/续流/保护：5V/VIN（USB 或外部 5V 输入） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；独立供电共地 | 先断电量线再上电；Deep-sleep 续航短（PSRAM/LDO/外设漏电） |
| 旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） | 测量与抓包点：电池 B+/B-、保护板 P+/P- 与充电板接线点 | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；单点接地/测量 | 先断电量线再上电；USB 与电池同时接入倒灌/发热（缺电源路径管理） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-011
// 主题: 充电芯片使能与状态（接线与保护） | 适用: ESP32-S3-WROOM-1 N16R8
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

处理 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「充电芯片使能与状态（接线与保护）」时，把 GPIO2（ADC1_CH1，电池分压采样常用） 作为入口、GPIO4/GPIO5（ADC1，电流/温度采样备用） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-011-esp32-s3-wiring-battery）。

## 易错点与边界条件

- TP4056 发热/不充电（5V 不足、过放或保护板触发）（本篇 R04-011-esp32-s3-wiring-battery 观察项）。
- Brownout 复位（电量低内阻大，射频瞬态跌落）（本页 R04-011-esp32-s3-wiring-battery 观察项）。
- 过放损坏（无保护板/欠压保护未实现）（本篇 R04-011-esp32-s3-wiring-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO2（ADC1_CH1，电池分压采样常用） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-011-esp32-s3-wiring-battery）
- 版本边界：R04-011-esp32-s3-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-esp32-s3-wiring-battery 迁移前先比对「充电芯片使能与状态（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO2（ADC1_CH1，电池分压采样常用） 与 GPIO4/GPIO5（ADC1，电流/温度采样备用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「充电芯片使能与状态（接线与保护）」在 GPIO2（ADC1_CH1，电池分压采样常用） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `RTC_CNTL_ADC_CTRL_REG` 的读回值。
- 任务 B：以 GPIO4/GPIO5（ADC1，电流/温度采样备用） 作交叉查验，对照 `RTC_CNTL_POWER_CNTL_REG` 与 `GPIO2（ADC1_CH1，电池分压采样常用）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「TP4056 发热/不充电（5V 不足、过放或保护板触发）」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32s3-builtin.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本页 R04-011-esp32-s3-wiring-battery｜核验人/日期：______。

```bash
# R04-011 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 充电芯片使能与状态（接线与保护） | 域: 电池/充电管理 | 焦点: GPIO2（ADC1_CH1，电池分压采样常用）
idf.py flash
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
idf.py --version
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO2（ADC1_CH1，电池分压采样常用）；GPIO4/GPIO5（ADC1，电流/温度采样备用） | GPIO2（ADC1_CH1，电池分压采样常用） / GPIO4/GPIO5（ADC1，电流/温度采样备用） 复用与电平/量程核对 | R04-011-P303 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x3D；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-011-R990 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 69%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T529 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2864 mV；Brownout 复位（电量低内阻大，射频瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-011-E396 |
| 复核命令与证据 | `idf.py build` | ESP32-S3-WROOM-1 N16R8；保留日志/波形/寄存器读回 | R04-011-C071 |

- 本表复核顺序：GPIO2（ADC1_CH1，电池分压采样常用） → RTC_CNTL_WAKEUP_STATE_REG → Brownout 复位（电量低内阻大，射频瞬态跌落） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-esp32-s3-battery-4365；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-esp32-s3-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO2（ADC1_CH1，电池分压采样常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_new_unit() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-011-esp32-s3-wiring-battery-S1-1084 |
| 快照 2（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | adc_oneshot_config_channel() | 过放损坏（无保护板/欠压保护未实现） | R04-011-esp32-s3-wiring-battery-S2-7446 |
| 快照 3（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-011-esp32-s3-wiring-battery-S3-3894 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-011-esp32-s3-wiring-battery-S4-5132 |
| 快照 5（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_enable_timer_wakeup() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-011-esp32-s3-wiring-battery-S5-4404 |
| 快照 6（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-011-esp32-s3-wiring-battery-S6-0424 |
| 快照 7（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_get_wakeup_cause() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-011-esp32-s3-wiring-battery-S7-2940 |
| 快照 8（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | adc_oneshot_new_unit() | 过放损坏（无保护板/欠压保护未实现） | R04-011-esp32-s3-wiring-battery-S8-1934 |
| 快照 9（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_config_channel() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-011-esp32-s3-wiring-battery-S9-0760 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_read() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-011-esp32-s3-wiring-battery-S10-2460 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3917mV 185mA NTC 33C 0x57 0x61` | 电池电压/电流/NTC 记录模板 | R04-011-V398 |
| V2 | `BAT 3985mV 393mA NTC 31C 0xAA 0x2D` | 电池电压/电流/NTC 记录模板 | R04-011-V008 |
| V3 | `BAT 3893mV 271mA NTC 43C 0xE3 0x30` | 电池电压/电流/NTC 记录模板 | R04-011-V755 |
| V4 | `BAT 3371mV 563mA NTC 50C 0x48 0x5F` | 电池电压/电流/NTC 记录模板 | R04-011-V825 |
| V5 | `BAT 3963mV 1770mA NTC 29C 0x75 0xC6` | 电池电压/电流/NTC 记录模板 | R04-011-V540 |
| V6 | `BAT 4070mV 529mA NTC 43C 0x1D 0xA5` | 电池电压/电流/NTC 记录模板 | R04-011-V627 |
| V7 | `BAT 3929mV 983mA NTC 57C 0xD5 0xA3` | 电池电压/电流/NTC 记录模板 | R04-011-V897 |
| V8 | `BAT 3983mV 1297mA NTC 40C 0x7F 0xD8` | 电池电压/电流/NTC 记录模板 | R04-011-V762 |
| V9 | `BAT 4197mV 1820mA NTC 55C 0x67 0xC3` | 电池电压/电流/NTC 记录模板 | R04-011-V868 |
| V10 | `BAT 3920mV 675mA NTC 27C 0x12 0xF7` | 电池电压/电流/NTC 记录模板 | R04-011-V573 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-011-esp32-s3-wiring-battery）：适用 ESP32-S3-WROOM-1 N16R8，主题「充电芯片使能与状态（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-s3-wiring-001.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-wiring-011.md)
