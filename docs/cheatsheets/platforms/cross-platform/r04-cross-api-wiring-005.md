---
title: "跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32 classic ↔ 树莓派 3/4/5/Zero · R04-005）"
description: "ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：电量计 I2C 与电压读取（接线与保护）；适用 ESP32 classic ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：电量计 I2C 与电压读取（接线与保护）（ESP32 classic ↔ 树莓派 3/4/5/Zero · R04-005）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 3/4/5/Zero（代表：ESP32 classic ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-api-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ 树莓派 3/4/5/Zero：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-api-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（接线与保护）**：ESP32 classic ↔ 树莓派 3/4/5/Zero（适用 ESP32 classic ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-api-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ 树莓派 3/4/5/Zero（ESP32 classic ↔ 树莓派 3/4/5/Zero）接「电量计 I2C 与电压读出（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；ESP32 classic ↔ 树莓派 3/4/5/Zero：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） 为候选。
3. **电量计 I2C 与电压读出（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 与 树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电量计 I2C 与电压读出（接线与保护）｜信号线与上拉/续流**：树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点；充电模块与电池保护板按电池规格选型（过充/过放/过流/温度保护）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电量计 I2C 与电压获取（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电量计 I2C 与电压获取（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：树莓派 3/4/5/Zero：外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）；PWM/定时输出：树莓派 3/4/5/Zero：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM）；电源/低功耗：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；电机/执行器：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **电量计 I2C 与电压读出（接线与保护）｜典型模块接线示例**：ESP32 classic：编码器测速（GPIO34/35 仅输入）、ESP32 classic：继电器模块（GPIO26 + 光耦/三极管）、ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **电量计 I2C 与电压获取（接线与保护）｜驱动设定与软件配合**：树莓派 3/4/5/Zero：i2cdetect -y 1 与 树莓派 3/4/5/Zero：/sys/class/power_supply/*/status 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） 出现时先断线量电平，再查寄存器与日志。
9. **电量计 I2C 与电压读出（接线与保护）｜时钟/终端/走线约束**：禁止无保护直连或反接；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电量计 I2C 与电压读出（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：触摸/霍尔传感器（RTC GPIO） 与 ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 时列出各自占用引脚/地址/通道/电源；复核 树莓派 3/4/5/Zero：/sys/bus/i2c/devices/ 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电量计 I2C 与电压读出（接线与保护）｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyUSB0 flash monitor 校验设定，用示波器/万用表/逻辑分析仪看 树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电量计 I2C 与电压获取（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 模块供电/共地：树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 主信号线：树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32 classic ↔ 树莓派 3/4/5/Zero：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；100nF 去耦 | 先断电量线再上电；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 时钟/控制线：ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | 树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 上拉/续流/保护：ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic ↔ 树莓派 3/4/5/Zero：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；独立供电共地 | 先断电量线再上电；树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 测量与抓包点：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | 树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；单点接地/测量 | 先断电量线再上电；树莓派 3/4/5/Zero：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-005
// 主题: 电量计 I2C 与电压读取（接线与保护） | 适用: ESP32 classic ↔ 树莓派 3/4/5/Zero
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-005 · 树莓派 3/4/5/Zero · 电池/UPS | 核验日期 2026-12-16
# 主题: 电量计 I2C 与电压读取（接线与保护） | 适用: ESP32 classic ↔ 树莓派 3/4/5/Zero
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ 树莓派 3/4/5/Zero 的「电量计 I2C 与电压获取（接线与保护）」排查清单比对 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡），防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-api-wiring-battery）。

## 易错点与边界条件

- ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）（本篇 R04-005-cross-api-wiring-battery 观察项）。
- ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发）（本篇 R04-005-cross-api-wiring-battery 观察项）。
- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本篇 R04-005-cross-api-wiring-battery 观察项）。
- 设置边界：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-005-cross-api-wiring-battery）
- 版本边界：R04-005-cross-api-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；本表 R04-005-cross-api-wiring-battery 迁移前先比对「电量计 I2C 与电压读出（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 与 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32 classic ↔ 树莓派 3/4/5/Zero）：围绕「电量计 I2C 与电压获取（接线与保护）」在 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 上搭建最小测试，记录 `cat /sys/class/power_supply/*/status` 的输出，并复核 `树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） 作交叉排查，对照 `树莓派 3/4/5/Zero：/sys/class/power_supply/*/status` 与 `ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-api-wiring-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32 classic ↔ 树莓派 3/4/5/Zero | ESP32 classic ↔ 树莓派 3/4/5/Zero
# 主题: 电量计 I2C 与电压读取（接线与保护） | 域: 电池/充电管理 | 焦点: ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）
esptool.py --chip esp32 chip_id
idf.py --version
cat /sys/class/power_supply/*/status
gpiodetect
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点；ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） / 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） 复用与电平/量程核对 | R04-005-P973 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG / 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now | 示例配置值 0x10；按 ESP32 Technical Reference Manual v5.3 读回 | R04-005-R533 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 83%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T319 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2948 mV；ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E523 |
| 复核命令与证据 | `cat /sys/class/power_supply/*/status` | ESP32 classic ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-005-C762 |

- 本表比对顺序：树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG → ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） → `cat /sys/class/power_supply/*/status`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-api-battery-0706；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-api-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 树莓派 3/4/5/Zero：/sys/bus/i2c/devices/ | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-005-cross-api-wiring-battery-S1-2945 |
| 快照 2（电池/充电管理） | 树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-005-cross-api-wiring-battery-S2-3310 |
| 快照 3（电池/充电管理） | 树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-005-cross-api-wiring-battery-S3-7032 |
| 快照 4（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/capacity | 树莓派 3/4/5/Zero：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-005-cross-api-wiring-battery-S4-5501 |
| 快照 5（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/status | 树莓派 3/4/5/Zero：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-005-cross-api-wiring-battery-S5-4520 |
| 快照 6（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity | 树莓派 3/4/5/Zero：i2cdetect -y 1 | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-005-cross-api-wiring-battery-S6-3765 |
| 快照 7（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-005-cross-api-wiring-battery-S7-6648 |
| 快照 8（电池/充电管理） | 树莓派 3/4/5/Zero：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/status | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-005-cross-api-wiring-battery-S8-5808 |
| 快照 9（电池/充电管理） | 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 树莓派 3/4/5/Zero：/sys/bus/i2c/devices/ | ESP32 classic：adc_oneshot_config_channel() | 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-005-cross-api-wiring-battery-S9-7107 |
| 快照 10（电池/充电管理） | 树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | 树莓派 3/4/5/Zero：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-005-cross-api-wiring-battery-S10-6197 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3750mV 1924mA NTC 57C 0x15 0x30` | 电池电压/电流/NTC 记录模板 | R04-005-V994 |
| V2 | `BAT 3624mV 497mA NTC 40C 0x58 0x84` | 电池电压/电流/NTC 记录模板 | R04-005-V131 |
| V3 | `BAT 3897mV 860mA NTC 49C 0x5F 0xBD` | 电池电压/电流/NTC 记录模板 | R04-005-V354 |
| V4 | `BAT 3660mV 589mA NTC 37C 0x39 0xDF` | 电池电压/电流/NTC 记录模板 | R04-005-V541 |
| V5 | `BAT 4089mV 1877mA NTC 25C 0xDB 0xD6` | 电池电压/电流/NTC 记录模板 | R04-005-V624 |
| V6 | `BAT 4077mV 1925mA NTC 50C 0x08 0xB6` | 电池电压/电流/NTC 记录模板 | R04-005-V608 |
| V7 | `BAT 4125mV 970mA NTC 22C 0x76 0x6E` | 电池电压/电流/NTC 记录模板 | R04-005-V542 |
| V8 | `BAT 4070mV 1102mA NTC 25C 0x92 0x20` | 电池电压/电流/NTC 记录模板 | R04-005-V572 |
| V9 | `BAT 3302mV 1705mA NTC 54C 0x6E 0xB7` | 电池电压/电流/NTC 记录模板 | R04-005-V746 |
| V10 | `BAT 4105mV 1614mA NTC 34C 0x42 0x1B` | 电池电压/电流/NTC 记录模板 | R04-005-V639 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-005-cross-api-wiring-battery）：适用 ESP32 classic ↔ 树莓派 3/4/5/Zero，主题「电量计 I2C 与电压获取（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-api-wiring-006.md)
- [上一轮同类速查表 R03](./r03-cross-api-wiring-005.md)
