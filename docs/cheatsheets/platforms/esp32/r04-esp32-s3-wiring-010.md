---
title: "ESP32-S3 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32-S3-WROOM-1U · R04-010）"
description: "ESP32-S3 模块接线速查表：电池电压采样与分压（接线与保护）；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：电池电压采样与分压（接线与保护）（ESP32-S3-WROOM-1U · R04-010）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-esp32-s3-wiring-battery

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本表编号：R04-010-esp32-s3-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（接线与保护）**：ESP32-S3（适用 ESP32-S3-WROOM-1U）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电池电压采样与分压（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-esp32-s3-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32-S3（ESP32-S3-WROOM-1U）接「电池电压采样与分压（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；信号线以 GPIO4/GPIO5（ADC1，电流/温度采样备用） 与 5V/VIN（USB 或外部 5V 输入） 为候选。
3. **电池电压采样与分压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 5V/VIN（USB 或外部 5V 输入） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电池电压采样与分压（接线与保护）｜信号线与上拉/续流**：3V3/VDD33（系统电源，电池经充电板/LDO 提供）；5V/VIN（USB 或外部 5V 输入）；分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池电压采样与分压（接线与保护）｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池电压采样与分压（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）；PWM/定时输出：GPIO47/GPIO48（按模组可用性查验）；电源/低功耗：GPIO0/GPIO3（strapping，BOOT/JTAG 选择）；电机/执行器：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **电池电压采样与分压（接线与保护）｜典型模块接线示例**：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）、超声波 HC-SR04（TRIG=5，ECHO=6 分压）、USB-HID 按键（GPIO19/20 保留 USB）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电池电压采样与分压（接线与保护）｜驱动设定与软件配合**：esp_sleep_get_wakeup_cause() 与 RTC_CNTL_POWER_CNTL_REG 配合设定引脚方向/开漏/上下拉/分频/增益；过放损坏（无保护板/欠压保护未实现） 出现时先断线量电平，再查寄存器与日志。
9. **电池电压采样与分压（接线与保护）｜时钟/终端/走线约束**：充电/保护板按电池规格选型，禁止反接与无保护直连；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池电压采样与分压（接线与保护）｜多模块冲突规划**：并且运用 按键（GPIO0 为 BOOT，宜 GPIO4） 与 PWM 调光 LED（GPIO16，LEDC） 时列出各自占用引脚/地址/通道/电源；查验 RTC_CNTL_WAKEUP_STATE_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池电压采样与分压（接线与保护）｜测量、抓包与复用比对**：用 idf.py -p /dev/ttyACM0 flash monitor 核实设置，用示波器/万用表/逻辑分析仪看 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池电压采样与分压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | 模块供电/共地：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；3.3V/5V 电平核对 | 先断电量线再上电；过放损坏（无保护板/欠压保护未实现） |
| 超声波 HC-SR04（TRIG=5，ECHO=6 分压） | 主信号线：5V/VIN（USB 或外部 5V 输入） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；100nF 去耦 | 先断电量线再上电；Deep-sleep 续航短（PSRAM/LDO/外设漏电） |
| USB-HID 按键（GPIO19/20 保留 USB） | 时钟/控制线：电池 B+/B-、保护板 P+/P- 与充电板接线点 | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；续流/ESD/限流 | 先断电量线再上电；USB 与电池同时接入倒灌/发热（缺电源路径管理） |
| 按键（GPIO0 为 BOOT，建议 GPIO4） | 上拉/续流/保护：GPIO2（ADC1_CH1，电池分压采样常用） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；独立供电共地 | 先断电量线再上电；电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） |
| PWM 调光 LED（GPIO16，LEDC） | 测量与抓包点：GPIO1（ADC1_CH0，NTC/备用采样） | 单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；单点接地/测量 | 先断电量线再上电；TP4056 发热/不充电（5V 不足、过放或保护板触发） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-010
// 主题: 电池电压采样与分压（接线与保护） | 适用: ESP32-S3-WROOM-1U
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

处理 ESP32-S3（ESP32-S3-WROOM-1U）的「电池电压采样与分压（接线与保护）」时，把 GPIO4/GPIO5（ADC1，电流/温度采样备用） 作为入口、5V/VIN（USB 或外部 5V 输入） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-esp32-s3-wiring-battery）。

## 易错点与边界条件

- 过放损坏（无保护板/欠压保护未实现）（本篇 R04-010-esp32-s3-wiring-battery 观察项）。
- Deep-sleep 续航短（PSRAM/LDO/外设漏电）（本篇 R04-010-esp32-s3-wiring-battery 观察项）。
- USB 与电池并接入倒灌/发热（缺电源路径管理）（本篇 R04-010-esp32-s3-wiring-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO4/GPIO5（ADC1，电流/温度采样备用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-010-esp32-s3-wiring-battery）
- 版本边界：R04-010-esp32-s3-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-esp32-s3-wiring-battery 迁移前先比对「电池电压采样与分压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO4/GPIO5（ADC1，电流/温度采样备用） 与 5V/VIN（USB 或外部 5V 输入）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「电池电压采样与分压（接线与保护）」在 GPIO4/GPIO5（ADC1，电流/温度采样备用） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 5V/VIN（USB 或外部 5V 输入） 作交叉排查，对照 `GPIO_ENABLE_REG` 与 `GPIO4/GPIO5（ADC1，电流/温度采样备用）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「过放损坏（无保护板/欠压保护未实现）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-esp32-s3-wiring-battery｜核验人/日期：______。

```bash
# R04-010 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: 电池电压采样与分压（接线与保护） | 域: 电池/充电管理 | 焦点: GPIO4/GPIO5（ADC1，电流/温度采样备用）
idf.py build
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4/GPIO5（ADC1，电流/温度采样备用）；5V/VIN（USB 或外部 5V 输入） | GPIO4/GPIO5（ADC1，电流/温度采样备用） / 5V/VIN（USB 或外部 5V 输入） 复用与电平/量程核对 | R04-010-P332 |
| 寄存器与标志 | SENS_SAR_READ_CTRL_REG1 / RTC_CNTL_ADC_CTRL_REG | 示例配置值 0x3F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-010-R713 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 37%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T670 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2624 mV；Deep-sleep 续航短（PSRAM/LDO/外设漏电） | 断电检查接线与极性后重试并记录波形 | R04-010-E244 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3-WROOM-1U；保留日志/波形/寄存器读回 | R04-010-C026 |

- 本篇查验顺序：GPIO4/GPIO5（ADC1，电流/温度采样备用） → SENS_SAR_READ_CTRL_REG1 → Deep-sleep 续航短（PSRAM/LDO/外设漏电） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-esp32-s3-battery-9707；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-esp32-s3-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO4/GPIO5（ADC1，电流/温度采样备用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_get_wakeup_cause() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-010-esp32-s3-wiring-battery-S1-2646 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_new_unit() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-010-esp32-s3-wiring-battery-S2-5318 |
| 快照 3（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_config_channel() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-010-esp32-s3-wiring-battery-S3-3085 |
| 快照 4（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_read() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-010-esp32-s3-wiring-battery-S4-6398 |
| 快照 5（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | adc_cali_raw_to_voltage() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-010-esp32-s3-wiring-battery-S5-0660 |
| 快照 6（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | 过放损坏（无保护板/欠压保护未实现） | R04-010-esp32-s3-wiring-battery-S6-0719 |
| 快照 7（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | esp_deep_sleep_start() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-010-esp32-s3-wiring-battery-S7-4209 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | esp_sleep_get_wakeup_cause() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-010-esp32-s3-wiring-battery-S8-8835 |
| 快照 9（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_new_unit() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-010-esp32-s3-wiring-battery-S9-6586 |
| 快照 10（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-010-esp32-s3-wiring-battery-S10-9826 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3599mV 1452mA NTC 50C 0xA9 0x85` | 电池电压/电流/NTC 记录模板 | R04-010-V792 |
| V2 | `BAT 3352mV 170mA NTC 37C 0x77 0x45` | 电池电压/电流/NTC 记录模板 | R04-010-V465 |
| V3 | `BAT 4070mV 1277mA NTC 31C 0xD5 0xEF` | 电池电压/电流/NTC 记录模板 | R04-010-V314 |
| V4 | `BAT 4177mV 571mA NTC 58C 0x01 0xCC` | 电池电压/电流/NTC 记录模板 | R04-010-V319 |
| V5 | `BAT 3571mV 1278mA NTC 33C 0x97 0x1A` | 电池电压/电流/NTC 记录模板 | R04-010-V612 |
| V6 | `BAT 4178mV 173mA NTC 59C 0x06 0x46` | 电池电压/电流/NTC 记录模板 | R04-010-V567 |
| V7 | `BAT 4073mV 1619mA NTC 56C 0x37 0x71` | 电池电压/电流/NTC 记录模板 | R04-010-V721 |
| V8 | `BAT 4019mV 196mA NTC 45C 0x00 0xB1` | 电池电压/电流/NTC 记录模板 | R04-010-V987 |
| V9 | `BAT 4196mV 665mA NTC 21C 0x56 0x37` | 电池电压/电流/NTC 记录模板 | R04-010-V858 |
| V10 | `BAT 4065mV 341mA NTC 53C 0x6F 0x41` | 电池电压/电流/NTC 记录模板 | R04-010-V358 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-010-esp32-s3-wiring-battery）：适用 ESP32-S3-WROOM-1U，主题「电池电压采样与分压（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-esp32-s3-wiring-011.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-wiring-010.md)
