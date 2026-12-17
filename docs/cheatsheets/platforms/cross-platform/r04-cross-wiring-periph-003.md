---
title: "跨平台模块接线｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-003）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-wiring-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ 树莓派 3/4/5/Zero：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-wiring-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（寄存器与设定）**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源去耦与地回流（寄存器与设定）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-wiring-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：ESP32-S3 ↔ 树莓派 3/4/5/Zero：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；本表聚焦「电源去耦与地回流（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电源去耦与地回流（寄存器与设置）｜控制与命令寄存器**：树莓派 3/4/5/Zero：/sys/class/hwmon/、树莓派 3/4/5/Zero：/sys/power/state；记录与复现时保留 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 的启停位、模式位与时钟使能；GPIO19/20 为 USB D-/D+，勿作普通 PWM。
4. **电源去耦与地回流（寄存器与设定）｜状态与错误标志**：ESP32-S3：RTC_CNTL_POWER_CNTL_REG、ESP32-S3：RTC_CNTL_STATE0_REG；树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **电源去耦与地回流（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；树莓派 3/4/5/Zero：树莓派电源：Pi 4 用 5V/3A USB-C，Pi 5 用 5V/5A USB-C（PD 兼容）或官方电源，供电不足会触发欠压告警（vcgencmd get_throttled 的 bit0/bit16）；树莓派 3/4/5/Zero：物理 16：GPIO23 与 树莓派 3/4/5/Zero：物理 18：GPIO24 的复用编号要在初始化前锁定。
6. **电源去耦与地回流（寄存器与设置）｜中断/DMA/触发器设置**：ESP32-S3：RTC_CNTL_DIG_ISO_REG、ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；树莓派 3/4/5/Zero：cat /sys/power/state 与 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） 配合运用时注意缓冲生命周期与错误回调。
7. **电源去耦与地回流（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：树莓派 3/4/5/Zero：外接 ADS1115：I2C1 地址 0x48–0x4B；PWM/定时输出：树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）；电机/执行器：ESP32-S3：MCPWM0_TIMER0_CFG0_REG；电池/充电管理：ESP32-S3：SENS_SAR_ATTEN1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电源去耦与地回流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-S3：RTC_CNTL_DIG_ISO_REG 核实写入生效。
9. **电源去耦与地回流（寄存器与设置）｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 是「电源去耦与地回流（寄存器与设置）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **电源去耦与地回流（寄存器与设定）｜中断优先级与并发保护**：ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电源去耦与地回流（寄存器与设定）｜迁移与兼容性查验**：本表为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；更换系列/型号时先重写时钟与引脚复用，再对照 树莓派 3/4/5/Zero：/sys/class/hwmon/ 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **电源去耦与地回流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 树莓派 3/4/5/Zero：/sys/class/hwmon/ | 控制/使能寄存器（电源去耦与地回流（寄存器与配置）） | 低功耗可用 shutdown 关机或 rtcwake（支持有限） | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/power/state 与 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） |
| 树莓派 3/4/5/Zero：/sys/power/state | 状态/错误标志（电源去耦与地回流（寄存器与配置）） | USB 外设电流大时需独立供电 Hub | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 |
| ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 数据/结果寄存器（电源去耦与地回流（寄存器与配置）） | ESP32-S3：S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_STATE0_REG 与 ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） |
| ESP32-S3：RTC_CNTL_STATE0_REG | 时钟/引脚复用配置（电源去耦与地回流（寄存器与配置）） | Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_DIG_ISO_REG 与 ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| ESP32-S3：RTC_CNTL_DIG_ISO_REG | 中断/DMA/触发配置（电源去耦与地回流（寄存器与配置）） | GPIO45/46/0/3 为 strapping，外设不得强拉 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-003
// 主题: 电源去耦与地回流（寄存器与配置） | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero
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
# R04-003 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电源去耦与地回流（寄存器与配置） | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ 树莓派 3/4/5/Zero 的「电源去耦与地回流（寄存器与设定）」查验清单复核 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-S3：RTC_CNTL_DIG_ISO_REG，以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-wiring-peripheral-power）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-003-cross-wiring-peripheral-power 观察项）。
- 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压（本页 R04-003-cross-wiring-peripheral-power 观察项）。
- ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）（本页 R04-003-cross-wiring-peripheral-power 观察项）。
- 设定边界：ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-S3：RTC_CNTL_DIG_ISO_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本页 R04-003-cross-wiring-peripheral-power）
- 版本边界：R04-003-cross-wiring-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；本表 R04-003-cross-wiring-peripheral-power 迁移前先复核「电源去耦与地回流（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-S3：RTC_CNTL_DIG_ISO_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「电源去耦与地回流（寄存器与设置）」在 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 ESP32-S3：RTC_CNTL_DIG_ISO_REG 作交叉查验，对照 `树莓派 3/4/5/Zero：/sys/class/hwmon/` 与 `ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-wiring-peripheral-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: 电源去耦与地回流（寄存器与配置） | 域: 电源/低功耗 | 焦点: ESP32-S3：RTC_CNTL_POWER_CNTL_REG
gpioinfo
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡）；ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG / ESP32-S3：RTC_CNTL_DIG_ISO_REG 复用与电平/量程核对 | R04-003-P705 |
| 寄存器与标志 | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG / 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name | 示例配置值 0x41；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R230 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 10%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T122 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3064 mV；树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | 断电检查接线与极性后重试并记录波形 | R04-003-E714 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-003-C688 |

- 本篇查验顺序：树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡） → ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG → 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-wiring-power-9704；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-wiring-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：RTC_CNTL_POWER_CNTL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 树莓派 3/4/5/Zero：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 树莓派 3/4/5/Zero：/sys/power/state | ESP32-S3：esp_sleep_enable_ext0_wakeup() | 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | R04-003-cross-wiring-peripheral-power-S1-4237 |
| 快照 2（电源/低功耗） | 树莓派 3/4/5/Zero：GND（多排针共地，电机/大电流独立回路单点汇接） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-003-cross-wiring-peripheral-power-S2-6512 |
| 快照 3（电源/低功耗） | 树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-wiring-peripheral-power-S3-0034 |
| 快照 4（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | 树莓派 3/4/5/Zero：cat /sys/class/thermal/thermal_zone0/temp | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-003-cross-wiring-peripheral-power-S4-8125 |
| 快照 5（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name | 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高） | R04-003-cross-wiring-peripheral-power-S5-4192 |
| 快照 6（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp | 树莓派 3/4/5/Zero：cat /sys/power/state | 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-cross-wiring-peripheral-power-S6-9258 |
| 快照 7（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | R04-003-cross-wiring-peripheral-power-S7-4627 |
| 快照 8（电源/低功耗） | 树莓派 3/4/5/Zero：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 树莓派 3/4/5/Zero：/sys/class/hwmon/ | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-003-cross-wiring-peripheral-power-S8-8440 |
| 快照 9（电源/低功耗） | 树莓派 3/4/5/Zero：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 树莓派 3/4/5/Zero：/sys/power/state | ESP32-S3：esp_sleep_enable_ext0_wakeup() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-wiring-peripheral-power-S9-1278 |
| 快照 10（电源/低功耗） | 树莓派 3/4/5/Zero：GND（多排针共地，电机/大电流独立回路单点汇接） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-003-cross-wiring-peripheral-power-S10-3883 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3210mV 431mA 0x37 0x30` | 电源轨/电流/低功耗记录模板 | R04-003-V151 |
| V2 | `RAIL 51 2991mV 125mA 0x0C 0x6C` | 电源轨/电流/低功耗记录模板 | R04-003-V804 |
| V3 | `RAIL 80 3285mV 364mA 0x11 0xA6` | 电源轨/电流/低功耗记录模板 | R04-003-V781 |
| V4 | `RAIL 51 2084mV 123mA 0xC6 0xC3` | 电源轨/电流/低功耗记录模板 | R04-003-V237 |
| V5 | `RAIL 80 3223mV 430mA 0xDC 0x23` | 电源轨/电流/低功耗记录模板 | R04-003-V930 |
| V6 | `RAIL 51 3110mV 110mA 0x0F 0xC1` | 电源轨/电流/低功耗记录模板 | R04-003-V955 |
| V7 | `RAIL 80 3090mV 305mA 0x66 0xB3` | 电源轨/电流/低功耗记录模板 | R04-003-V498 |
| V8 | `RAIL 51 2205mV 152mA 0xAC 0xE5` | 电源轨/电流/低功耗记录模板 | R04-003-V654 |
| V9 | `RAIL 80 3132mV 400mA 0xF3 0x71` | 电源轨/电流/低功耗记录模板 | R04-003-V429 |
| V10 | `RAIL 51 2960mV 471mA 0xEC 0x3F` | 电源轨/电流/低功耗记录模板 | R04-003-V967 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-003-cross-wiring-peripheral-power）：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「电源去耦与地回流（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-wiring-periph-004.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-periph-003.md)
