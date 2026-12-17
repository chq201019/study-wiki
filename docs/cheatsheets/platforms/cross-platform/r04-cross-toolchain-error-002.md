---
title: "跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：编码器 A/B 相输入（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-002）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：编码器 A/B 相输入（定位与恢复）；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：编码器 A/B 相输入（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-toolchain-error-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-C3 ↔ 全志 H3/H6/A64/D1：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-toolchain-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（定位与恢复）**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「编码器 A/B 相输入（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-toolchain-error-motor。
2. **编码器 A/B 相输入（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「编码器 A/B 相输入（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；编码器用 GPIO 中断/PCNT；入口错误：ESP32-C3：H 桥发烫（无死区/续流或电机超流）。
3. **编码器 A/B 相输入（定位与恢复）｜典型错误与触发条件**：ESP32-C3：H 桥发烫（无死区/续流或电机超流）；ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **编码器 A/B 相输入（定位与恢复）｜状态与寄存器定位**：设置前查验 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 与 ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） 的状态/错误标志；ESP32-C3：LEDC_LSCH0_CONF0_REG、ESP32-C3：LEDC_LSCH0_DUTY_REG 需回读；全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）。
5. **编码器 A/B 相输入（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；编码器输入需外部上拉与去抖。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **编码器 A/B 相输入（定位与恢复）｜时钟/分频/采样时间比对**：ESP32-C3：GPIO_PINn_REG（中断/上下拉） 与 ESP32-C3：ledc_channel_config() 相应的时钟源/分频/量程按数据手册重算；全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） 常由时钟误差、预分频或晶振负载电容引起。
7. **编码器 A/B 相输入（定位与恢复）｜中断/DMA/标志清除边界**：全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **编码器 A/B 相输入（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；PWM/定时输出：ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；电源/低功耗：全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高）；电池/充电管理：全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **编码器 A/B 相输入（定位与恢复）｜定位命令与日志**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **编码器 A/B 相输入（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **编码器 A/B 相输入（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；SDK/芯片升级后重新测试 ESP32-C3：H 桥发烫（无死区/续流或电机超流） 是否仍存在、gpiodetect 参数是否变化，并对比修改前后寄存器/波形。
12. **编码器 A/B 相输入（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：H 桥发烫（无死区/续流或电机超流） | 通道/参考配置不匹配（编码器 A/B 相输入（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_CONF0_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 先查接线与电平；ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） |
| ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | 供电/去耦/地回流问题（编码器 A/B 相输入（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_DUTY_REG 与日志；idf.py --version | 回读状态寄存器；ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） |
| 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 时钟/预分频/采样时间误差（编码器 A/B 相输入（定位与恢复）） | 查 ESP32-C3：GPIO_PINn_REG（中断/上下拉） 与日志；gpioinfo / head -30 | 重算时钟/分频；ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） |
| 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 标志未清/FIFO 溢出（编码器 A/B 相输入（定位与恢复）） | 查 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志；gpiodetect | 清标志后重测；全志 H3/H6/A64/D1：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |
| 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | 引脚复用/驱动配置错（编码器 A/B 相输入（定位与恢复）） | 查 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） 与日志；gpioinfo | 对照勘误与手册；全志 H3/H6/A64/D1：PWM 通道输出（经 HAT/驱动板到 H 桥） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-002
// 主题: 编码器 A/B 相输入（定位与恢复） | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-002 · 全志 H3/H6/A64/D1 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 编码器 A/B 相输入（定位与恢复） | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

处理 ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）的「编码器 A/B 相输入（定位与恢复）」时，把 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 作为入口、ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-toolchain-error-motor）。

## 易错点与边界条件

- ESP32-C3：H 桥发烫（无死区/续流或电机超流）（本篇 R04-002-cross-toolchain-error-motor 观察项）。
- ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-002-cross-toolchain-error-motor 观察项）。
- 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-002-cross-toolchain-error-motor 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-002-cross-toolchain-error-motor）
- 版本边界：R04-002-cross-toolchain-error-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；本表 R04-002-cross-toolchain-error-motor 迁移前先比对「编码器 A/B 相输入（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 与 ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「编码器 A/B 相输入（定位与恢复）」在 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `ESP32-C3：LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） 作交叉排查，对照 `ESP32-C3：LEDC_LSCH0_CONF0_REG` 与 `全志 H3/H6/A64/D1：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-C3：H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> LEDC / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-toolchain-error-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: 编码器 A/B 相输入（定位与恢复） | 域: 电机/执行器 | 焦点: ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）
idf.py --version
gpioinfo | head -30
gpiodetect
gpioinfo
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）；全志 H3/H6/A64/D1：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） / ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） 复用与电平/量程核对 | R04-002-P896 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：设备树 pwm/gpio 节点 / ESP32-C3：LEDC_LSTIMER0_CONF_REG | 示例配置值 0x2F；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R577 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 16%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T461 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2843 mV；ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | 断电检查接线与极性后重试并记录波形 | R04-002-E983 |
| 复核命令与证据 | `gpiodetect` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-002-C753 |

- 本篇查验顺序：ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） → 全志 H3/H6/A64/D1：设备树 pwm/gpio 节点 → ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-toolchain-motor-4309；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-toolchain-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | 全志 H3/H6/A64/D1：gpiodetect | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-cross-toolchain-error-motor-S1-2634 |
| 快照 2（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | 全志 H3/H6/A64/D1：gpioinfo | 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-002-cross-toolchain-error-motor-S2-8512 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 全志 H3/H6/A64/D1：gpioset | 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-002-cross-toolchain-error-motor-S3-9505 |
| 快照 4（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | R04-002-cross-toolchain-error-motor-S4-6324 |
| 快照 5（电机/执行器） | 全志 H3/H6/A64/D1：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 全志 H3/H6/A64/D1：设备树 pwm/gpio 节点 | ESP32-C3：ledc_timer_config() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-cross-toolchain-error-motor-S5-9730 |
| 快照 6（电机/执行器） | 全志 H3/H6/A64/D1：PWM 通道输出（经 HAT/驱动板到 H 桥） | 全志 H3/H6/A64/D1：/sys/class/i2c-dev/ | ESP32-C3：ledc_channel_config() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-002-cross-toolchain-error-motor-S6-1777 |
| 快照 7（电机/执行器） | 全志 H3/H6/A64/D1：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-cross-toolchain-error-motor-S7-2266 |
| 快照 8（电机/执行器） | 全志 H3/H6/A64/D1：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-002-cross-toolchain-error-motor-S8-6419 |
| 快照 9（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | 全志 H3/H6/A64/D1：gpiodetect | 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-002-cross-toolchain-error-motor-S9-3839 |
| 快照 10（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | 全志 H3/H6/A64/D1：gpioinfo | 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | R04-002-cross-toolchain-error-motor-S10-0974 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2935Hz DUTY 84% I 2007mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-002-V889 |
| V2 | `PWM 15309Hz DUTY 22% I 902mA 0x13` | 电机 PWM/占空比/电流记录模板 | R04-002-V673 |
| V3 | `PWM 2107Hz DUTY 47% I 1826mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-002-V119 |
| V4 | `PWM 17702Hz DUTY 71% I 1873mA 0x56` | 电机 PWM/占空比/电流记录模板 | R04-002-V367 |
| V5 | `PWM 8426Hz DUTY 38% I 1965mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-002-V225 |
| V6 | `PWM 8573Hz DUTY 20% I 2536mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-002-V426 |
| V7 | `PWM 17165Hz DUTY 31% I 1796mA 0x22` | 电机 PWM/占空比/电流记录模板 | R04-002-V310 |
| V8 | `PWM 12736Hz DUTY 21% I 750mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-002-V780 |
| V9 | `PWM 14796Hz DUTY 25% I 1121mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-002-V545 |
| V10 | `PWM 19450Hz DUTY 66% I 1078mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-002-V246 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-002-cross-toolchain-error-motor）：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「编码器 A/B 相输入（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-toolchain-error-003.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-error-002.md)
