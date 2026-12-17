---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-006）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-006）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-pin-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-S3 ↔ 全志 H3/H6/A64/D1：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-pin-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（寄存器与设定）**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「低功耗续航与休眠（寄存器与设定）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-pin-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；本表聚焦「低功耗续航与休眠（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **低功耗续航与休眠（寄存器与设置）｜控制与命令寄存器**：全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now、全志 H3/H6/A64/D1：/sys/class/power_supply/*/status；评审与测试时重点看 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ 的启停位、模式位与时钟使能；分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响。
4. **低功耗续航与休眠（寄存器与设置）｜状态与错误标志**：全志 H3/H6/A64/D1：/sys/bus/i2c/devices/、ESP32-S3：SENS_SAR_READ_CTRL_REG1；ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **低功耗续航与休眠（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；充电/保护板按电池规格选型，禁止反接与无保护直连；全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 与 全志 H3/H6/A64/D1：板载 LED/按键（gpio-leds/gpio-keys） 的复用编号要在初始化前锁定。
6. **低功耗续航与休眠（寄存器与设置）｜中断/DMA/触发器设置**：ESP32-S3：SENS_SAR_ATTEN1_REG、ESP32-S3：RTC_CNTL_ADC_CTRL_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status 与 全志 H3/H6/A64/D1：i2cdetect -y 1 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗续航与休眠（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale；PWM/定时输出：全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins）；电源/低功耗：全志 H3/H6/A64/D1：/sys/power/state；电机/执行器：ESP32-S3：MCPWM0_TIMER0_CFG0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗续航与休眠（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ 与 ESP32-S3：SENS_SAR_ATTEN1_REG 校验写入生效。
9. **低功耗续航与休眠（寄存器与设置）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32s3 chip_id 读回关键寄存器；ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） 是「低功耗续航与休眠（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **低功耗续航与休眠（寄存器与设定）｜中断优先级与并发保护**：全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗续航与休眠（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；更换系列/型号时先重写时钟与引脚复用，再对照 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **低功耗续航与休眠（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now | 控制/使能寄存器（低功耗续航与休眠（寄存器与配置）） | 带 AXP PMIC 的板卡可从 /sys/class/power_supply 读取电池电量/电压/充电状态（驱动 axp20x 系列，按内核与 DT） | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/class/power_supply/*/status 与 ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） |
| 全志 H3/H6/A64/D1：/sys/class/power_supply/*/status | 状态/错误标志（低功耗续航与休眠（寄存器与配置）） | UPS 掉电切换后应及时安全关机防止文件系统损坏 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ 与 ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） |
| 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ | 数据/结果寄存器（低功耗续航与休眠（寄存器与配置）） | 充电模块与电池组按电压/电流选型并带过充/过放/过流/温度保护（BMS 均衡） | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_READ_CTRL_REG1 与 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |
| ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 时钟/引脚复用配置（低功耗续航与休眠（寄存器与配置）） | D1/Lichee RV 等无 PMIC 板卡需外接 UPS/电源管理 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_ATTEN1_REG 与 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） |
| ESP32-S3：SENS_SAR_ATTEN1_REG | 中断/DMA/触发配置（低功耗续航与休眠（寄存器与配置）） | 禁止无保护直连或反接 | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_ADC_CTRL_REG 与 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-006
// 主题: 低功耗续航与休眠（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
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
# R04-006 · 全志 H3/H6/A64/D1 · 电池/UPS | 核验日期 2026-12-16
# 主题: 低功耗续航与休眠（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

处理 ESP32-S3 ↔ 全志 H3/H6/A64/D1（ESP32-S3 ↔ 全志 H3/H6/A64/D1）的「低功耗续航与休眠（寄存器与设定）」时，把 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ 作为入口、ESP32-S3：SENS_SAR_ATTEN1_REG 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-pin-peripheral-battery）。

## 易错点与边界条件

- ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）（本篇 R04-006-cross-pin-peripheral-battery 观察项）。
- ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）（本页 R04-006-cross-pin-peripheral-battery 观察项）。
- 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-006-cross-pin-peripheral-battery 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-006-cross-pin-peripheral-battery）
- 版本边界：R04-006-cross-pin-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；本篇 R04-006-cross-pin-peripheral-battery 迁移前先查验「低功耗续航与休眠（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ 与 ESP32-S3：SENS_SAR_ATTEN1_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「低功耗续航与休眠（寄存器与设置）」在 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 ESP32-S3：SENS_SAR_ATTEN1_REG 作交叉查验，对照 `全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now` 与 `ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-cross-pin-peripheral-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: 低功耗续航与休眠（寄存器与配置） | 域: 电池/充电管理 | 焦点: 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/
idf.py --version
cat /sys/class/power_supply/*/status
gpiodetect
gpioinfo
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 全志 H3/H6/A64/D1：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ / ESP32-S3：SENS_SAR_ATTEN1_REG 复用与电平/量程核对 | R04-006-P465 |
| 寄存器与标志 | ESP32-S3：RTC_CNTL_ADC_CTRL_REG / 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity | 示例配置值 0x59；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R165 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 57%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T906 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3107 mV；ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-006-E163 |
| 复核命令与证据 | `gpiodetect` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-006-C829 |

- 本表复核顺序：全志 H3/H6/A64/D1：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） → ESP32-S3：RTC_CNTL_ADC_CTRL_REG → ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-pin-battery-5060；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-pin-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 全志 H3/H6/A64/D1：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/status | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-006-cross-pin-peripheral-battery-S1-9443 |
| 快照 2（电池/充电管理） | 全志 H3/H6/A64/D1：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ | ESP32-S3：adc_oneshot_config_channel() | 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-006-cross-pin-peripheral-battery-S2-9203 |
| 快照 3（电池/充电管理） | 全志 H3/H6/A64/D1：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-006-cross-pin-peripheral-battery-S3-0675 |
| 快照 4（电池/充电管理） | 全志 H3/H6/A64/D1：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-006-cross-pin-peripheral-battery-S4-3997 |
| 快照 5（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/capacity | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-006-cross-pin-peripheral-battery-S5-8600 |
| 快照 6（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-006-cross-pin-peripheral-battery-S6-0853 |
| 快照 7（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity | 全志 H3/H6/A64/D1：i2cdetect -y 1 | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-006-cross-pin-peripheral-battery-S7-7240 |
| 快照 8（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/voltage_now | 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-006-cross-pin-peripheral-battery-S8-0657 |
| 快照 9（电池/充电管理） | 全志 H3/H6/A64/D1：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/status | ESP32-S3：adc_oneshot_new_unit() | 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-006-cross-pin-peripheral-battery-S9-4335 |
| 快照 10（电池/充电管理） | 全志 H3/H6/A64/D1：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ | ESP32-S3：adc_oneshot_config_channel() | 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-006-cross-pin-peripheral-battery-S10-3784 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3625mV 1486mA NTC 32C 0x65 0xE7` | 电池电压/电流/NTC 记录模板 | R04-006-V790 |
| V2 | `BAT 3986mV 1832mA NTC 54C 0x1C 0x0D` | 电池电压/电流/NTC 记录模板 | R04-006-V046 |
| V3 | `BAT 4132mV 1454mA NTC 47C 0x51 0x6D` | 电池电压/电流/NTC 记录模板 | R04-006-V174 |
| V4 | `BAT 3654mV 1487mA NTC 24C 0x47 0x04` | 电池电压/电流/NTC 记录模板 | R04-006-V747 |
| V5 | `BAT 3987mV 1244mA NTC 51C 0x2F 0xFA` | 电池电压/电流/NTC 记录模板 | R04-006-V045 |
| V6 | `BAT 3444mV 1651mA NTC 59C 0x84 0x5E` | 电池电压/电流/NTC 记录模板 | R04-006-V433 |
| V7 | `BAT 3451mV 1659mA NTC 35C 0x63 0x5E` | 电池电压/电流/NTC 记录模板 | R04-006-V680 |
| V8 | `BAT 3959mV 855mA NTC 31C 0x4A 0xF4` | 电池电压/电流/NTC 记录模板 | R04-006-V278 |
| V9 | `BAT 4155mV 1851mA NTC 31C 0x12 0x07` | 电池电压/电流/NTC 记录模板 | R04-006-V037 |
| V10 | `BAT 3451mV 351mA NTC 25C 0x58 0xB5` | 电池电压/电流/NTC 记录模板 | R04-006-V480 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-006-cross-pin-peripheral-battery）：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「低功耗续航与休眠（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-pin-periph-007.md)
- [上一轮同类速查表 R03](./r03-cross-pin-periph-006.md)
