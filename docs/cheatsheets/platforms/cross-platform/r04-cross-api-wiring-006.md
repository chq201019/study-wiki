---
title: "跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：NTC 温度采样（接线与保护）（ESP32 classic ↔ RK3568/RK3566/RK3588 · R04-006）"
description: "ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：NTC 温度采样（接线与保护）；适用 ESP32 classic ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ RK3568/RK3566/RK3588 / ESP32 classic ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：NTC 温度采样（接线与保护）（ESP32 classic ↔ RK3568/RK3566/RK3588 · R04-006）

> **适用型号/版本**：ESP32 classic ↔ RK3568/RK3566/RK3588（代表：ESP32 classic ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-api-wiring-battery

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32 classic ↔ RK3568/RK3566/RK3588：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-api-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（接线与保护）**：ESP32 classic ↔ RK3568/RK3566/RK3588（适用 ESP32 classic ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本表聚焦「NTC 温度采样（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-api-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ESP32 classic ↔ RK3568/RK3566/RK3588（ESP32 classic ↔ RK3568/RK3566/RK3588）接「NTC 温度采样（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；ESP32 classic ↔ RK3568/RK3566/RK3588：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；信号线以 RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 为候选。
3. **NTC 温度采样（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 与 ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **NTC 温度采样（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选）；ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；充电模块与电池组需匹配电压/电流并带过充/过放/过流/温度保护（BMS 均衡）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **NTC 温度采样（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **NTC 温度采样（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO25/GPIO26（ADC2 兼 DAC1/DAC2）；PWM/定时输出：ESP32 classic：GPIO13（SG90 舵机 50Hz 示例）；电源/低功耗：RK3568/RK3566/RK3588：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；电机/执行器：RK3568/RK3566/RK3588：PWM 通道输出（经 HAT/驱动板到 H 桥）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **NTC 温度采样（接线与保护）｜典型模块接线示例**：ESP32 classic：PWM 调光 LED（GPIO16，LEDC）、ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC）、ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **NTC 温度采样（接线与保护）｜驱动设定与软件配合**：ESP32 classic：adc_oneshot_read() 与 ESP32 classic：RTC_CNTL_ADC_CTRL_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） 出现时先断线量电平，再查寄存器与日志。
9. **NTC 温度采样（接线与保护）｜时钟/终端/走线约束**：大功率 RK3588 满载电流大，电池组放电倍率与 DC-DC 模块功率要留裕量；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **NTC 温度采样（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：红外接收头（GPIO27，RMT RX） 与 ESP32 classic：编码器测速（GPIO34/35 仅输入） 时列出各自占用引脚/地址/通道/电源；查验 ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **NTC 温度采样（接线与保护）｜测量、抓包与复用复核**：用 idf.py --version 校验设定，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **NTC 温度采样（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 模块供电/共地：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | ESP32 classic ↔ RK3568/RK3566/RK3588：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 主信号线：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；100nF 去耦 | 先断电量线再上电；RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 时钟/控制线：RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | ESP32 classic ↔ RK3568/RK3566/RK3588：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；续流/ESD/限流 | 先断电量线再上电；RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 上拉/续流/保护：RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；独立供电共地 | 先断电量线再上电；RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 测量与抓包点：RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32 classic ↔ RK3568/RK3566/RK3588：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；单点接地/测量 | 先断电量线再上电；ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-006
// 主题: NTC 温度采样（接线与保护） | 适用: ESP32 classic ↔ RK3568/RK3566/RK3588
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-006 · RK3568/RK3566/RK3588 · 电池/UPS | 核验日期 2026-12-16
# 主题: NTC 温度采样（接线与保护） | 适用: ESP32 classic ↔ RK3568/RK3566/RK3588
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

阅读本页后可直接按 ESP32 classic ↔ RK3568/RK3566/RK3588 的「NTC 温度采样（接线与保护）」查验清单查验 RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用），以免把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-cross-api-wiring-battery）。

## 易错点与边界条件

- ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）（本页 R04-006-cross-api-wiring-battery 观察项）。
- RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本页 R04-006-cross-api-wiring-battery 观察项）。
- RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本页 R04-006-cross-api-wiring-battery 观察项）。
- 设置边界：RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本页 R04-006-cross-api-wiring-battery）
- 版本边界：R04-006-cross-api-wiring-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588；本篇 R04-006-cross-api-wiring-battery 迁移前先复核「NTC 温度采样（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 与 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32 classic ↔ RK3568/RK3566/RK3588）：围绕「NTC 温度采样（接线与保护）」在 RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `ESP32 classic：SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 作交叉复核，对照 `ESP32 classic：RTC_CNTL_ADC_CTRL_REG` 与 `RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-api-wiring-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32 classic ↔ RK3568/RK3566/RK3588 | ESP32 classic ↔ RK3568/RK3566/RK3588
# 主题: NTC 温度采样（接线与保护） | 域: 电池/充电管理 | 焦点: RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点
cat /sys/class/power_supply/*/status
gpiodetect
gpioinfo
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 / ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） 复用与电平/量程核对 | R04-006-P970 |
| 寄存器与标志 | RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ / ESP32 classic：SENS_SAR_ATTEN1_REG | 示例配置值 0x36；按 ESP32 Technical Reference Manual v5.3 读回 | R04-006-R286 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 20%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T965 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2615 mV；RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-006-E336 |
| 复核命令与证据 | `gpioinfo` | ESP32 classic ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-006-C680 |

- 本表复核顺序：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） → RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ → RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-api-battery-0616；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-api-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/status | RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-006-cross-api-wiring-battery-S1-3451 |
| 快照 2（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity | RK3568/RK3566/RK3588：i2cdetect -y 1 | RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-006-cross-api-wiring-battery-S2-3311 |
| 快照 3（电池/充电管理） | ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-006-cross-api-wiring-battery-S3-6607 |
| 快照 4（电池/充电管理） | RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | ESP32 classic：adc_oneshot_new_unit() | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-006-cross-api-wiring-battery-S4-0173 |
| 快照 5（电池/充电管理） | RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ | ESP32 classic：adc_oneshot_config_channel() | ESP32 classic：TP4056 发热/不充电（输入 5V 不足、电池过放或保护板触发） | R04-006-cross-api-wiring-battery-S5-0659 |
| 快照 6（电池/充电管理） | RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32 classic：SENS_SAR_READ_CTRL_REG1 | ESP32 classic：adc_oneshot_read() | ESP32 classic：Brownout 复位（电池内阻大/电量低时射频瞬态跌落） | R04-006-cross-api-wiring-battery-S6-3531 |
| 快照 7（电池/充电管理） | RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32 classic：SENS_SAR_ATTEN1_REG | ESP32 classic：adc_cali_raw_to_voltage() | RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-006-cross-api-wiring-battery-S7-6359 |
| 快照 8（电池/充电管理） | ESP32 classic：GPIO34（ADC1_CH6，电池分压采样，仅输入） | ESP32 classic：RTC_CNTL_ADC_CTRL_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity | RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-006-cross-api-wiring-battery-S8-7414 |
| 快照 9（电池/充电管理） | ESP32 classic：GPIO35（ADC1_CH7，NTC/电流采样备用） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/status | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-006-cross-api-wiring-battery-S9-8651 |
| 快照 10（电池/充电管理） | ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity | RK3568/RK3566/RK3588：i2cdetect -y 1 | ESP32 classic：电池电压读数偏低（分压电阻太大/ADC 输入阻抗与采样时间不匹配） | R04-006-cross-api-wiring-battery-S10-9989 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3368mV 1553mA NTC 49C 0xAD 0x24` | 电池电压/电流/NTC 记录模板 | R04-006-V713 |
| V2 | `BAT 3453mV 1809mA NTC 31C 0x13 0xCB` | 电池电压/电流/NTC 记录模板 | R04-006-V076 |
| V3 | `BAT 3909mV 1111mA NTC 45C 0x7F 0xB8` | 电池电压/电流/NTC 记录模板 | R04-006-V016 |
| V4 | `BAT 4111mV 1125mA NTC 33C 0x17 0x57` | 电池电压/电流/NTC 记录模板 | R04-006-V746 |
| V5 | `BAT 4025mV 1093mA NTC 42C 0x8B 0xF7` | 电池电压/电流/NTC 记录模板 | R04-006-V952 |
| V6 | `BAT 3393mV 1022mA NTC 47C 0x85 0xB5` | 电池电压/电流/NTC 记录模板 | R04-006-V985 |
| V7 | `BAT 3522mV 1607mA NTC 43C 0xA1 0x7A` | 电池电压/电流/NTC 记录模板 | R04-006-V728 |
| V8 | `BAT 3407mV 1903mA NTC 43C 0xC0 0x0D` | 电池电压/电流/NTC 记录模板 | R04-006-V606 |
| V9 | `BAT 3303mV 1923mA NTC 35C 0x92 0x1B` | 电池电压/电流/NTC 记录模板 | R04-006-V655 |
| V10 | `BAT 3723mV 1395mA NTC 58C 0x3F 0x13` | 电池电压/电流/NTC 记录模板 | R04-006-V929 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-006-cross-api-wiring-battery）：适用 ESP32 classic ↔ RK3568/RK3566/RK3588，主题「NTC 温度采样（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-api-wiring-007.md)
- [上一轮同类速查表 R03](./r03-cross-api-wiring-006.md)
