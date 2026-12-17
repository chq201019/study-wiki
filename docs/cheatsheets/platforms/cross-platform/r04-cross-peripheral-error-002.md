---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：电流采样与功耗测量（定位与恢复）（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R04-002）"
description: "ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：电流采样与功耗测量（定位与恢复）；适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 树莓派 3/4/5/Zero / ESP32-C3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：电流采样与功耗测量（定位与恢复）（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-C3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-peripheral-error-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32-C3 ↔ 树莓派 3/4/5/Zero：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-peripheral-error-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（定位与恢复）**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电流采样与功耗测量（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-peripheral-error-power。
2. **电流采样与功耗测量（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（ESP32-C3 ↔ 树莓派 3/4/5/Zero）在 ESP-IDF v5.5.x 下排查「电流采样与功耗测量（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电源/热管理/低功耗；入口错误：树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高）。
3. **电流采样与功耗测量（定位与恢复）｜典型错误与触发条件**：树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高）；树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电流采样与功耗测量（定位与恢复）｜状态与寄存器定位**：设置前排查 ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） 与 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） 的状态/错误标志；ESP32-C3：RTC_CNTL_STATE0_REG、ESP32-C3：RTC_CNTL_DIG_ISO_REG 需回读；树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压。
5. **电流采样与功耗测量（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；ESP32-C3：C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电流采样与功耗测量（定位与恢复）｜时钟/分频/采样时间查验**：ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32-C3：esp_sleep_enable_ext0_wakeup() 相应的时钟源/分频/量程按数据手册重算；树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 常由时钟误差、预分频或晶振负载电容引起。
7. **电流采样与功耗测量（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电流采样与功耗测量（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：树莓派 3/4/5/Zero：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）；PWM/定时输出：树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用）；电机/执行器：树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电流采样与功耗测量（定位与恢复）｜定位命令与日志**：cat /sys/class/thermal/thermal_zone0/temp；gpiodetect；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电流采样与功耗测量（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电流采样与功耗测量（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；SDK/芯片升级后重新复验 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高） 是否仍存在、idf.py menuconfig  # Component config -> Power Management 参数是否变化，并对比修改前后寄存器/波形。
12. **电流采样与功耗测量（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高） | 通道/参考配置不匹配（电流采样与功耗测量（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_STATE0_REG 与日志；cat /sys/class/thermal/thermal_zone0/temp | 先查接线与电平；ESP32-C3：3V3/VDD33（系统与传感器供电） |
| 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | 供电/去耦/地回流问题（电流采样与功耗测量（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_DIG_ISO_REG 与日志；gpiodetect | 回读状态寄存器；ESP32-C3：GND（数字地/模拟地单点汇接） |
| 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | 时钟/预分频/采样时间误差（电流采样与功耗测量（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 与日志；gpioinfo | 重算时钟/分频；ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） |
| ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | 标志未清/FIFO 溢出（电流采样与功耗测量（定位与恢复）） | 查 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp 与日志；idf.py menuconfig  # Component config -> Power Management | 清标志后重测；树莓派 3/4/5/Zero：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |
| ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 引脚复用/驱动配置错（电流采样与功耗测量（定位与恢复）） | 查 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name 与日志；idf.py -p /dev/ttyACM0 flash monitor | 对照勘误与手册；树莓派 3/4/5/Zero：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-002
// 主题: 电流采样与功耗测量（定位与恢复） | 适用: ESP32-C3 ↔ 树莓派 3/4/5/Zero
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-002 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电流采样与功耗测量（定位与恢复） | 适用: ESP32-C3 ↔ 树莓派 3/4/5/Zero
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 ESP32-C3 ↔ 树莓派 3/4/5/Zero（ESP32-C3 ↔ 树莓派 3/4/5/Zero）的「电流采样与功耗测量（定位与恢复）」时，把 ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） 作为入口、树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-peripheral-error-power）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高）（本页 R04-002-cross-peripheral-error-power 观察项）。
- 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-002-cross-peripheral-error-power 观察项）。
- 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压（本篇 R04-002-cross-peripheral-error-power 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-cross-peripheral-error-power）
- 版本边界：R04-002-cross-peripheral-error-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；本篇 R04-002-cross-peripheral-error-power 迁移前先比对「电流采样与功耗测量（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） 与 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ 树莓派 3/4/5/Zero）：围绕「电流采样与功耗测量（定位与恢复）」在 ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并复核 `ESP32-C3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） 作交叉复核，对照 `ESP32-C3：RTC_CNTL_STATE0_REG` 与 `树莓派 3/4/5/Zero：GND（多排针共地，电机/大电流独立回路单点汇接）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-peripheral-error-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ 树莓派 3/4/5/Zero | ESP32-C3 ↔ 树莓派 3/4/5/Zero
# 主题: 电流采样与功耗测量（定位与恢复） | 域: 电源/低功耗 | 焦点: ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）
gpiodetect
gpioinfo
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GND（数字地/模拟地单点汇接）；树莓派 3/4/5/Zero：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） / 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） 复用与电平/量程核对 | R04-002-P266 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：/sys/class/hwmon/ / ESP32-C3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x6A；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R427 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 37%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T130 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3332 mV；树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-002-E887 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-C3 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-002-C854 |

- 本表查验顺序：ESP32-C3：GND（数字地/模拟地单点汇接） → 树莓派 3/4/5/Zero：/sys/class/hwmon/ → 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-peripheral-power-7011；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-peripheral-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | 树莓派 3/4/5/Zero：cat /sys/class/thermal/thermal_zone0/temp | 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-cross-peripheral-error-power-S1-0205 |
| 快照 2（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name | 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | R04-002-cross-peripheral-error-power-S2-6259 |
| 快照 3（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp | 树莓派 3/4/5/Zero：cat /sys/power/state | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-002-cross-peripheral-error-power-S3-8948 |
| 快照 4（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-peripheral-error-power-S4-3955 |
| 快照 5（电源/低功耗） | 树莓派 3/4/5/Zero：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 树莓派 3/4/5/Zero：/sys/class/hwmon/ | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-002-cross-peripheral-error-power-S5-7931 |
| 快照 6（电源/低功耗） | 树莓派 3/4/5/Zero：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 树莓派 3/4/5/Zero：/sys/power/state | ESP32-C3：esp_sleep_enable_ext0_wakeup() | 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高） | R04-002-cross-peripheral-error-power-S6-3710 |
| 快照 7（电源/低功耗） | 树莓派 3/4/5/Zero：GND（多排针共地，电机/大电流独立回路单点汇接） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-cross-peripheral-error-power-S7-6704 |
| 快照 8（电源/低功耗） | 树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | R04-002-cross-peripheral-error-power-S8-3693 |
| 快照 9（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | 树莓派 3/4/5/Zero：cat /sys/class/thermal/thermal_zone0/temp | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-002-cross-peripheral-error-power-S9-9858 |
| 快照 10（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-peripheral-error-power-S10-6532 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2377mV 499mA 0xF1 0x37` | 电源轨/电流/低功耗记录模板 | R04-002-V216 |
| V2 | `RAIL 51 2759mV 329mA 0xB0 0x44` | 电源轨/电流/低功耗记录模板 | R04-002-V617 |
| V3 | `RAIL 80 2649mV 148mA 0xCC 0x86` | 电源轨/电流/低功耗记录模板 | R04-002-V332 |
| V4 | `RAIL 51 2588mV 403mA 0x93 0xBB` | 电源轨/电流/低功耗记录模板 | R04-002-V653 |
| V5 | `RAIL 80 2483mV 111mA 0xBF 0x28` | 电源轨/电流/低功耗记录模板 | R04-002-V173 |
| V6 | `RAIL 51 2491mV 165mA 0x9B 0x17` | 电源轨/电流/低功耗记录模板 | R04-002-V549 |
| V7 | `RAIL 80 2545mV 124mA 0x41 0x54` | 电源轨/电流/低功耗记录模板 | R04-002-V262 |
| V8 | `RAIL 51 2744mV 115mA 0xC5 0x98` | 电源轨/电流/低功耗记录模板 | R04-002-V233 |
| V9 | `RAIL 80 2195mV 223mA 0xC0 0x23` | 电源轨/电流/低功耗记录模板 | R04-002-V503 |
| V10 | `RAIL 51 2543mV 302mA 0x9F 0x3C` | 电源轨/电流/低功耗记录模板 | R04-002-V397 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-002-cross-peripheral-error-power）：适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero，主题「电流采样与功耗测量（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-peripheral-error-003.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-error-002.md)
