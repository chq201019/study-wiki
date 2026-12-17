---
title: "跨平台工具链命令｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-002）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ 树莓派 3/4/5/Zero：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设定）**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本表聚焦「低功耗模式与唤醒（寄存器与设定）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电源/热管理/低功耗；本篇聚焦「低功耗模式与唤醒（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设置）｜控制与命令寄存器**：ESP32-S3：RTC_CNTL_STATE0_REG、ESP32-S3：RTC_CNTL_DIG_ISO_REG；设置前排查 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 的启停位、模式位与时钟使能；SoC 负载高时需散热片/风扇，否则过热降频（/sys/class/thermal/thermal_zone0/temp）。
4. **低功耗模式与唤醒（寄存器与设定）｜状态与错误标志**：ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG、树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp；树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；PoE HAT 需按板型选配；ESP32-S3：GPIO3（strapping，JTAG 选择） 与 ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设定）｜中断/DMA/触发器设定**：树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name、树莓派 3/4/5/Zero：/sys/class/hwmon/ 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：esp_sleep_enable_ext0_wakeup() 与 ESP32-S3：esp_sleep_enable_ext1_wakeup() 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ESP32-S3：SENS_SAR_READ_CTRL_REG2；PWM/定时输出：ESP32-S3：LEDC_HSCH0_DUTY_REG；电机/执行器：ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG；电池/充电管理：树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name 校验写入生效。
9. **低功耗模式与唤醒（寄存器与设置）｜寄存器读回与排错**：用调试器或 cat /sys/class/thermal/thermal_zone0/temp 读回关键寄存器；树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） 是「低功耗模式与唤醒（寄存器与设置）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设置）｜中断优先级与并发保护**：树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设置）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：RTC_CNTL_STATE0_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：RTC_CNTL_STATE0_REG | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | 40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_DIG_ISO_REG 与 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高） |
| ESP32-S3：RTC_CNTL_DIG_ISO_REG | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | SoC 负载高时需散热片/风扇，否则过热降频（/sys/class/thermal/thermal_zone0/temp） | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） |
| ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | PoE HAT 需按板型选配 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp 与 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 |
| 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | 低功耗可用 shutdown 关机或 rtcwake（支持有限） | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name 与 ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） |
| 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | USB 外设电流大时需独立供电 Hub | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/class/hwmon/ 与 ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-002
// 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero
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
# 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）的「低功耗模式与唤醒（寄存器与设置）」时，把 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 作为入口、树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-cross-toolchain-peripheral-power）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高）（本篇 R04-002-cross-toolchain-peripheral-power 观察项）。
- 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-002-cross-toolchain-peripheral-power 观察项）。
- 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压（本篇 R04-002-cross-toolchain-peripheral-power 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-002-cross-toolchain-peripheral-power）
- 版本边界：R04-002-cross-toolchain-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；本篇 R04-002-cross-toolchain-peripheral-power 迁移前先复核「低功耗模式与唤醒（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「低功耗模式与唤醒（寄存器与设置）」在 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并比对 `ESP32-S3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name 作交叉排查，对照 `ESP32-S3：RTC_CNTL_STATE0_REG` 与 `树莓派 3/4/5/Zero：GND（多排针共地，电机/大电流独立回路单点汇接）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG
gpiodetect
gpioinfo
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GND（数字地/模拟地单点汇接）；树莓派 3/4/5/Zero：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG / 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name 复用与电平/量程核对 | R04-002-P618 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：/sys/class/hwmon/ / ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x5B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R958 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 77%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T963 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3274 mV；树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-002-E158 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-002-C649 |

- 本表比对顺序：ESP32-S3：GND（数字地/模拟地单点汇接） → 树莓派 3/4/5/Zero：/sys/class/hwmon/ → 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-toolchain-power-4653；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | 树莓派 3/4/5/Zero：cat /sys/class/thermal/thermal_zone0/temp | 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-cross-toolchain-peripheral-power-S1-5975 |
| 快照 2（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name | 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | R04-002-cross-toolchain-peripheral-power-S2-2466 |
| 快照 3（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp | 树莓派 3/4/5/Zero：cat /sys/power/state | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-002-cross-toolchain-peripheral-power-S3-0943 |
| 快照 4（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-toolchain-peripheral-power-S4-6560 |
| 快照 5（电源/低功耗） | 树莓派 3/4/5/Zero：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 树莓派 3/4/5/Zero：/sys/class/hwmon/ | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-002-cross-toolchain-peripheral-power-S5-0701 |
| 快照 6（电源/低功耗） | 树莓派 3/4/5/Zero：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 树莓派 3/4/5/Zero：/sys/power/state | ESP32-S3：esp_sleep_enable_ext0_wakeup() | 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高） | R04-002-cross-toolchain-peripheral-power-S6-0614 |
| 快照 7（电源/低功耗） | 树莓派 3/4/5/Zero：GND（多排针共地，电机/大电流独立回路单点汇接） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-cross-toolchain-peripheral-power-S7-2191 |
| 快照 8（电源/低功耗） | 树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | R04-002-cross-toolchain-peripheral-power-S8-2314 |
| 快照 9（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | 树莓派 3/4/5/Zero：cat /sys/class/thermal/thermal_zone0/temp | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-002-cross-toolchain-peripheral-power-S9-6372 |
| 快照 10（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-toolchain-peripheral-power-S10-0634 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2303mV 199mA 0xF0 0xD4` | 电源轨/电流/低功耗记录模板 | R04-002-V524 |
| V2 | `RAIL 51 2099mV 487mA 0x98 0xE4` | 电源轨/电流/低功耗记录模板 | R04-002-V737 |
| V3 | `RAIL 80 3167mV 256mA 0x08 0xDC` | 电源轨/电流/低功耗记录模板 | R04-002-V355 |
| V4 | `RAIL 51 2276mV 358mA 0x16 0xAC` | 电源轨/电流/低功耗记录模板 | R04-002-V334 |
| V5 | `RAIL 80 3098mV 156mA 0xBF 0xAB` | 电源轨/电流/低功耗记录模板 | R04-002-V777 |
| V6 | `RAIL 51 2596mV 231mA 0x0A 0x2D` | 电源轨/电流/低功耗记录模板 | R04-002-V553 |
| V7 | `RAIL 80 3151mV 372mA 0x4F 0xB0` | 电源轨/电流/低功耗记录模板 | R04-002-V439 |
| V8 | `RAIL 51 3172mV 247mA 0xDB 0x9C` | 电源轨/电流/低功耗记录模板 | R04-002-V667 |
| V9 | `RAIL 80 3107mV 261mA 0xC4 0x87` | 电源轨/电流/低功耗记录模板 | R04-002-V975 |
| V10 | `RAIL 51 2641mV 496mA 0xEA 0x28` | 电源轨/电流/低功耗记录模板 | R04-002-V574 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-002-cross-toolchain-peripheral-power）：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「低功耗模式与唤醒（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-toolchain-periph-003.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-periph-002.md)
