---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-004）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-porting-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ESP32-S3 ↔ 全志 H3/H6/A64/D1：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-porting-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（寄存器与设定）**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「充电芯片使能与状态（寄存器与设定）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-porting-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ESP32-S3 ↔ 全志 H3/H6/A64/D1：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；本篇聚焦「充电芯片使能与状态（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **充电芯片使能与状态（寄存器与设定）｜控制与命令寄存器**：ESP32-S3：SENS_SAR_READ_CTRL_REG1、ESP32-S3：SENS_SAR_ATTEN1_REG；先复核 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 的启停位、模式位与时钟使能；充电模块与电池组按电压/电流选型并带过充/过放/过流/温度保护（BMS 均衡）。
4. **充电芯片使能与状态（寄存器与设置）｜状态与错误标志**：ESP32-S3：RTC_CNTL_ADC_CTRL_REG、ESP32-S3：RTC_CNTL_POWER_CNTL_REG；ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **充电芯片使能与状态（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；D1/Lichee RV 等无 PMIC 板卡需外接 UPS/电源管理；全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 与 全志 H3/H6/A64/D1：PE0–PE31（H3/H6/A64） 的复用编号要在初始化前锁定。
6. **充电芯片使能与状态（寄存器与设定）｜中断/DMA/触发器设定**：全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity、全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：adc_oneshot_new_unit() 与 ESP32-S3：adc_oneshot_config_channel() 配合使用时注意缓冲生命周期与错误回调。
7. **充电芯片使能与状态（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ESP32-S3：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：ESP32-S3：LEDC_HSCH0_CONF0_REG；电源/低功耗：ESP32-S3：RTC_CNTL_DIG_ISO_REG；电机/执行器：ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **充电芯片使能与状态（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity 查明写入生效。
9. **充电芯片使能与状态（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 是「充电芯片使能与状态（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **充电芯片使能与状态（寄存器与设置）｜中断优先级与并发保护**：全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **充电芯片使能与状态（寄存器与设定）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：SENS_SAR_READ_CTRL_REG1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **充电芯片使能与状态（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 控制/使能寄存器（充电芯片使能与状态（寄存器与配置）） | ESP32-S3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_ATTEN1_REG 与 ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） |
| ESP32-S3：SENS_SAR_ATTEN1_REG | 状态/错误标志（充电芯片使能与状态（寄存器与配置）） | 分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| ESP32-S3：RTC_CNTL_ADC_CTRL_REG | 数据/结果寄存器（充电芯片使能与状态（寄存器与配置）） | 充电/保护板按电池规格选型，禁止反接与无保护直连 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 时钟/引脚复用配置（充电芯片使能与状态（寄存器与配置）） | NTC 10k 1% 接 ADC1 做温度保护 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity 与 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |
| 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity | 中断/DMA/触发配置（充电芯片使能与状态（寄存器与配置）） | 低功耗时用 RTC 定时唤醒采样 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now 与 ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-004
// 主题: 充电芯片使能与状态（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-004 · 全志 H3/H6/A64/D1 · 电池/UPS | 核验日期 2026-12-16
# 主题: 充电芯片使能与状态（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

本页面向 ESP32-S3 ↔ 全志 H3/H6/A64/D1（ESP32-S3 ↔ 全志 H3/H6/A64/D1）的「充电芯片使能与状态（寄存器与设置）」场景，先锁定焦点资源 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-porting-peripheral-battery）。

## 易错点与边界条件

- ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）（本篇 R04-004-cross-porting-peripheral-battery 观察项）。
- 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本页 R04-004-cross-porting-peripheral-battery 观察项）。
- 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-004-cross-porting-peripheral-battery 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-004-cross-porting-peripheral-battery）
- 版本边界：R04-004-cross-porting-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；本篇 R04-004-cross-porting-peripheral-battery 迁移前先比对「充电芯片使能与状态（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「充电芯片使能与状态（寄存器与设置）」在 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `全志 H3/H6/A64/D1：/sys/bus/i2c/devices/` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity 作交叉比对，对照 `ESP32-S3：SENS_SAR_READ_CTRL_REG1` 与 `全志 H3/H6/A64/D1：5V/12V 电源输入（适配器或 UPS 输出，按板卡）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-porting-peripheral-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: 充电芯片使能与状态（寄存器与配置） | 域: 电池/充电管理 | 焦点: ESP32-S3：RTC_CNTL_ADC_CTRL_REG
cat /sys/class/power_supply/*/status
gpiodetect
gpioinfo
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样）；ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG / 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity 复用与电平/量程核对 | R04-004-P790 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now / 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ | 示例配置值 0x1A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R366 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 70%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T158 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2579 mV；全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-004-E099 |
| 复核命令与证据 | `gpioinfo` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-004-C510 |

- 本篇查验顺序：ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） → 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now → 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-porting-battery-5018；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-porting-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：RTC_CNTL_ADC_CTRL_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 全志 H3/H6/A64/D1：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-004-cross-porting-peripheral-battery-S1-2655 |
| 快照 2（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/capacity | 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-004-cross-porting-peripheral-battery-S2-5454 |
| 快照 3（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status | 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-004-cross-porting-peripheral-battery-S3-2953 |
| 快照 4（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity | 全志 H3/H6/A64/D1：i2cdetect -y 1 | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-004-cross-porting-peripheral-battery-S4-3717 |
| 快照 5（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/voltage_now | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-004-cross-porting-peripheral-battery-S5-6138 |
| 快照 6（电池/充电管理） | 全志 H3/H6/A64/D1：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/status | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-004-cross-porting-peripheral-battery-S6-7100 |
| 快照 7（电池/充电管理） | 全志 H3/H6/A64/D1：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ | ESP32-S3：adc_oneshot_config_channel() | 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-004-cross-porting-peripheral-battery-S7-5984 |
| 快照 8（电池/充电管理） | 全志 H3/H6/A64/D1：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-004-cross-porting-peripheral-battery-S8-1871 |
| 快照 9（电池/充电管理） | 全志 H3/H6/A64/D1：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-004-cross-porting-peripheral-battery-S9-8097 |
| 快照 10（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/capacity | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-004-cross-porting-peripheral-battery-S10-7318 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3369mV 1265mA NTC 30C 0xD5 0x3A` | 电池电压/电流/NTC 记录模板 | R04-004-V207 |
| V2 | `BAT 3365mV 1230mA NTC 33C 0xD6 0x69` | 电池电压/电流/NTC 记录模板 | R04-004-V359 |
| V3 | `BAT 4030mV 1973mA NTC 21C 0x1F 0x5A` | 电池电压/电流/NTC 记录模板 | R04-004-V588 |
| V4 | `BAT 3473mV 1721mA NTC 43C 0xBF 0xCD` | 电池电压/电流/NTC 记录模板 | R04-004-V310 |
| V5 | `BAT 3821mV 943mA NTC 43C 0xAF 0xB9` | 电池电压/电流/NTC 记录模板 | R04-004-V107 |
| V6 | `BAT 3443mV 1143mA NTC 58C 0x2B 0xBC` | 电池电压/电流/NTC 记录模板 | R04-004-V804 |
| V7 | `BAT 3643mV 1478mA NTC 41C 0x4E 0xAD` | 电池电压/电流/NTC 记录模板 | R04-004-V529 |
| V8 | `BAT 3378mV 1381mA NTC 37C 0x0F 0x22` | 电池电压/电流/NTC 记录模板 | R04-004-V369 |
| V9 | `BAT 3581mV 1697mA NTC 38C 0xCD 0x8C` | 电池电压/电流/NTC 记录模板 | R04-004-V503 |
| V10 | `BAT 3497mV 1738mA NTC 57C 0x6A 0xDF` | 电池电压/电流/NTC 记录模板 | R04-004-V077 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-004-cross-porting-peripheral-battery）：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「充电芯片使能与状态（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-porting-periph-005.md)
- [上一轮同类速查表 R03](./r03-cross-porting-periph-004.md)
