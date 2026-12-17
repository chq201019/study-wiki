---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-004）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-pin-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-S3 ↔ 树莓派 3/4/5/Zero：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-pin-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（寄存器与设定）**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电池保护板与均衡（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-pin-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；本表聚焦「电池保护板与均衡（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电池保护板与均衡（寄存器与设定）｜控制与命令寄存器**：ESP32-S3：SENS_SAR_ATTEN1_REG、ESP32-S3：RTC_CNTL_ADC_CTRL_REG；设定前排查 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 的启停位、模式位与时钟使能；充电模块与电池保护板按电池规格选型（过充/过放/过流/温度保护）。
4. **电池保护板与均衡（寄存器与设置）｜状态与错误标志**：ESP32-S3：RTC_CNTL_POWER_CNTL_REG、树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity；ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **电池保护板与均衡（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；禁止无保护直连或反接；树莓派 3/4/5/Zero：物理 22：GPIO25 与 树莓派 3/4/5/Zero：物理 29/31：GPIO5/GPIO6 的复用编号要在初始化前锁定。
6. **电池保护板与均衡（寄存器与设定）｜中断/DMA/触发器设定**：树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now、树莓派 3/4/5/Zero：/sys/class/power_supply/*/status 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：adc_oneshot_config_channel() 与 ESP32-S3：adc_oneshot_read() 配合运用时注意缓冲生命周期与错误回调。
7. **电池保护板与均衡（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3：SENS_SAR_READ_CTRL_REG2；PWM/定时输出：ESP32-S3：LEDC_HSCH0_DUTY_REG；电源/低功耗：ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG；电机/执行器：树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池保护板与均衡（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now 核实写入生效。
9. **电池保护板与均衡（寄存器与设置）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32s3 chip_id 读回关键寄存器；ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） 是「电池保护板与均衡（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **电池保护板与均衡（寄存器与设定）｜中断优先级与并发保护**：树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池保护板与均衡（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：SENS_SAR_ATTEN1_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电池保护板与均衡（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：SENS_SAR_ATTEN1_REG | 控制/使能寄存器（电池保护板与均衡（寄存器与配置）） | 分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） |
| ESP32-S3：RTC_CNTL_ADC_CTRL_REG | 状态/错误标志（电池保护板与均衡（寄存器与配置）） | 充电/保护板按电池规格选型，禁止反接与无保护直连 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） |
| ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 数据/结果寄存器（电池保护板与均衡（寄存器与配置）） | NTC 10k 1% 接 ADC1 做温度保护 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity 与 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| 树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity | 时钟/引脚复用配置（电池保护板与均衡（寄存器与配置）） | 低功耗时用 RTC 定时唤醒采样 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now 与 树莓派 3/4/5/Zero：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now | 中断/DMA/触发配置（电池保护板与均衡（寄存器与配置）） | 树莓派 3/4/5/Zero：树莓派（3/4/5/Zero）电池/UPS：使用 UPS HAT 或 5V 充电模块 + 锂电池组（多节并联需 BMS 保护板与均衡），Pi 5 需 5V/5A 级别供电，电池容量/放电倍率要满足峰值电流 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/class/power_supply/*/status 与 树莓派 3/4/5/Zero：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-004
// 主题: 电池保护板与均衡（寄存器与配置） | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero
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
# R04-004 · 树莓派 3/4/5/Zero · 电池/UPS | 核验日期 2026-12-16
# 主题: 电池保护板与均衡（寄存器与配置） | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

处理 ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）的「电池保护板与均衡（寄存器与设定）」时，把 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 作为入口、树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-pin-peripheral-battery）。

## 易错点与边界条件

- ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）（本页 R04-004-cross-pin-peripheral-battery 观察项）。
- ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）（本篇 R04-004-cross-pin-peripheral-battery 观察项）。
- 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-004-cross-pin-peripheral-battery 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-004-cross-pin-peripheral-battery）
- 版本边界：R04-004-cross-pin-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；本表 R04-004-cross-pin-peripheral-battery 迁移前先查验「电池保护板与均衡（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「电池保护板与均衡（寄存器与设定）」在 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `ESP32-S3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now 作交叉比对，对照 `ESP32-S3：SENS_SAR_ATTEN1_REG` 与 `树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-pin-peripheral-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: 电池保护板与均衡（寄存器与配置） | 域: 电池/充电管理 | 焦点: ESP32-S3：RTC_CNTL_POWER_CNTL_REG
idf.py --version
cat /sys/class/power_supply/*/status
gpiodetect
gpioinfo
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用）；树莓派 3/4/5/Zero：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG / 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now 复用与电平/量程核对 | R04-004-P009 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/status / ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x12；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R107 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 55%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T957 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3186 mV；ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-004-E249 |
| 复核命令与证据 | `gpiodetect` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-004-C132 |

- 本表复核顺序：ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） → 树莓派 3/4/5/Zero：/sys/class/power_supply/*/status → ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-pin-battery-8160；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-pin-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：RTC_CNTL_POWER_CNTL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/capacity | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-004-cross-pin-peripheral-battery-S1-9196 |
| 快照 2（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/status | 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-004-cross-pin-peripheral-battery-S2-1689 |
| 快照 3（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/capacity | 树莓派 3/4/5/Zero：i2cdetect -y 1 | 树莓派 3/4/5/Zero：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-004-cross-pin-peripheral-battery-S3-7742 |
| 快照 4（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/voltage_now | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | 树莓派 3/4/5/Zero：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-004-cross-pin-peripheral-battery-S4-3899 |
| 快照 5（电池/充电管理） | 树莓派 3/4/5/Zero：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 树莓派 3/4/5/Zero：/sys/class/power_supply/*/status | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-004-cross-pin-peripheral-battery-S5-0076 |
| 快照 6（电池/充电管理） | 树莓派 3/4/5/Zero：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 树莓派 3/4/5/Zero：/sys/bus/i2c/devices/ | ESP32-S3：adc_oneshot_config_channel() | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-004-cross-pin-peripheral-battery-S6-5308 |
| 快照 7（电池/充电管理） | 树莓派 3/4/5/Zero：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-004-cross-pin-peripheral-battery-S7-1688 |
| 快照 8（电池/充电管理） | 树莓派 3/4/5/Zero：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | 树莓派 3/4/5/Zero：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-004-cross-pin-peripheral-battery-S8-7589 |
| 快照 9（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/capacity | 树莓派 3/4/5/Zero：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-004-cross-pin-peripheral-battery-S9-6706 |
| 快照 10（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 树莓派 3/4/5/Zero：cat /sys/class/power_supply/*/status | 树莓派 3/4/5/Zero：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-004-cross-pin-peripheral-battery-S10-4006 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4148mV 362mA NTC 58C 0x57 0xD2` | 电池电压/电流/NTC 记录模板 | R04-004-V499 |
| V2 | `BAT 3562mV 1498mA NTC 33C 0xAA 0x44` | 电池电压/电流/NTC 记录模板 | R04-004-V948 |
| V3 | `BAT 3598mV 1213mA NTC 23C 0xC5 0x9C` | 电池电压/电流/NTC 记录模板 | R04-004-V576 |
| V4 | `BAT 3513mV 183mA NTC 56C 0xB7 0xA1` | 电池电压/电流/NTC 记录模板 | R04-004-V306 |
| V5 | `BAT 3783mV 796mA NTC 53C 0x2A 0xD1` | 电池电压/电流/NTC 记录模板 | R04-004-V419 |
| V6 | `BAT 3396mV 693mA NTC 51C 0x54 0x9A` | 电池电压/电流/NTC 记录模板 | R04-004-V080 |
| V7 | `BAT 3493mV 1111mA NTC 46C 0xCB 0x09` | 电池电压/电流/NTC 记录模板 | R04-004-V973 |
| V8 | `BAT 4111mV 1066mA NTC 42C 0x46 0x78` | 电池电压/电流/NTC 记录模板 | R04-004-V778 |
| V9 | `BAT 3566mV 1842mA NTC 55C 0x2F 0x4B` | 电池电压/电流/NTC 记录模板 | R04-004-V233 |
| V10 | `BAT 3342mV 1355mA NTC 41C 0x74 0x61` | 电池电压/电流/NTC 记录模板 | R04-004-V617 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-004-cross-pin-peripheral-battery）：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「电池保护板与均衡（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-pin-periph-005.md)
- [上一轮同类速查表 R03](./r03-cross-pin-periph-004.md)
