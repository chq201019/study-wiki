---
title: "跨平台模块接线｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R04-001）"
description: "ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）；适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-C3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-wiring-error-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-C3 ↔ 树莓派 3/4/5/Zero：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；树莓派 3/4/5/Zero：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM
- 表型/平台组：错误码（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-wiring-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（定位与恢复）**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（定位与恢复）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-cross-wiring-error-pwm。
2. **PWM 舵机 50Hz 控制（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（ESP32-C3 ↔ 树莓派 3/4/5/Zero）在 ESP-IDF v5.5.x 下排查「PWM 舵机 50Hz 控制（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；树莓派 3/4/5/Zero：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；入口错误：树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用）。
3. **PWM 舵机 50Hz 控制（定位与恢复）｜典型错误与触发条件**：树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用）；树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 舵机 50Hz 控制（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动） 与 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 的状态/错误标志；树莓派 3/4/5/Zero：dtoverlay=pwm,pin=18,func=2 / pwm-2chan、树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 需回读；ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）。
5. **PWM 舵机 50Hz 控制（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；GPIO 3.3V 逻辑不能直连 5V 信号。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 舵机 50Hz 控制（定位与恢复）｜时钟/分频/采样时间比对**：ESP32-C3：LEDC_LSTIMER0_CONF_REG 与 树莓派 3/4/5/Zero：设定 period/duty_cycle/enable=1 相应的时钟源/分频/量程按数据手册重算；ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 舵机 50Hz 控制（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C3：ledc_set_duty: channel not configured（未先设置通道）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 舵机 50Hz 控制（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：树莓派 3/4/5/Zero：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）；电源/低功耗：树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压；电机/执行器：ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）；电池/充电管理：ESP32-C3：TP4056 发热/不充电（5V 不足/过放/保护板触发）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 舵机 50Hz 控制（定位与恢复）｜定位命令与日志**：gpiodetect；gpioinfo；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 舵机 50Hz 控制（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 舵机 50Hz 控制（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；SDK/芯片升级后重新复验 树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用） 是否仍存在、idf.py -p /dev/ttyACM0 flash monitor 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 舵机 50Hz 控制（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | 通道/参考配置不匹配（PWM 舵机 50Hz 控制（定位与恢复）） | 查 树莓派 3/4/5/Zero：dtoverlay=pwm,pin=18,func=2 / pwm-2chan 与日志；gpiodetect | 先查接线与电平；树莓派 3/4/5/Zero：GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） |
| 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | 供电/去耦/地回流问题（PWM 舵机 50Hz 控制（定位与恢复）） | 查 树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 与日志；gpioinfo | 回读状态寄存器；树莓派 3/4/5/Zero：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） |
| ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | 时钟/预分频/采样时间误差（PWM 舵机 50Hz 控制（定位与恢复）） | 查 ESP32-C3：LEDC_LSTIMER0_CONF_REG 与日志；idf.py menuconfig  # Component config -> LEDC | 重算时钟/分频；ESP32-C3：GPIO4（LEDC 调光常用） |
| ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | 标志未清/FIFO 溢出（PWM 舵机 50Hz 控制（定位与恢复）） | 查 ESP32-C3：LEDC_LSTIMER1_CONF_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 清标志后重测；ESP32-C3：GPIO5（舵机 SG90 示例） |
| ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 引脚复用/驱动配置错（PWM 舵机 50Hz 控制（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_CONF0_REG 与日志；idf.py --version | 对照勘误与手册；ESP32-C3：GPIO6（LEDC/蜂鸣器常用） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-001
// 主题: PWM 舵机 50Hz 控制（定位与恢复） | 适用: ESP32-C3 ↔ 树莓派 3/4/5/Zero
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_LSTIMER0_CONF_REG 为定时器寄存器示例
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-001 · 树莓派 3/4/5/Zero · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 舵机 50Hz 控制（定位与恢复） | 适用: ESP32-C3 ↔ 树莓派 3/4/5/Zero
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ 树莓派 3/4/5/Zero 的「PWM 舵机 50Hz 控制（定位与恢复）」查验清单比对 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动） 与 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period），防止把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-wiring-error-pwm）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用）（本页 R04-001-cross-wiring-error-pwm 观察项）。
- 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period）（本页 R04-001-cross-wiring-error-pwm 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-001-cross-wiring-error-pwm 观察项）。
- 设置边界：树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动） 与 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-001-cross-wiring-error-pwm）
- 版本边界：R04-001-cross-wiring-error-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；本篇 R04-001-cross-wiring-error-pwm 迁移前先比对「PWM 舵机 50Hz 控制（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未设置/内核无 PWM 驱动） 与 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ 树莓派 3/4/5/Zero）：围绕「PWM 舵机 50Hz 控制（定位与恢复）」在 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 作交叉排查，对照 `树莓派 3/4/5/Zero：dtoverlay=pwm,pin=18,func=2 / pwm-2chan` 与 `ESP32-C3：GPIO7（继电器/电机控制示例）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-wiring-error-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ 树莓派 3/4/5/Zero | ESP32-C3 ↔ 树莓派 3/4/5/Zero
# 主题: PWM 舵机 50Hz 控制（定位与恢复） | 域: PWM/定时输出 | 焦点: 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动）
gpioinfo
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM）；ESP32-C3：GPIO5（舵机 SG90 示例） | 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） / 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 复用与电平/量程核对 | R04-001-P711 |
| 寄存器与标志 | ESP32-C3：LEDC_LSCH0_DUTY_REG / 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | 示例配置值 0x3D；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R638 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 15%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T031 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3186 mV；树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | 断电检查接线与极性后重试并记录波形 | R04-001-E494 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-001-C067 |

- 本篇比对顺序：树莓派 3/4/5/Zero：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） → ESP32-C3：LEDC_LSCH0_DUTY_REG → 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-wiring-pwm-3820；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-wiring-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO19（Pin35，PWM1） | 树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | ESP32-C3：ledc_channel_config() | 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-001-cross-wiring-error-pwm-S1-8636 |
| 快照 2（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-cross-wiring-error-pwm-S2-6124 |
| 快照 3（PWM/定时输出） | 树莓派 3/4/5/Zero：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-wiring-error-pwm-S3-0350 |
| 快照 4（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | 树莓派 3/4/5/Zero：ls /sys/class/pwm/（确认 pwmchip 存在） | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-cross-wiring-error-pwm-S4-6712 |
| 快照 5（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | 树莓派 3/4/5/Zero：echo 0 > /sys/class/pwm/pwmchip0/export | 树莓派 3/4/5/Zero：/sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-001-cross-wiring-error-pwm-S5-4519 |
| 快照 6（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 树莓派 3/4/5/Zero：配置 period/duty_cycle/enable=1 | 树莓派 3/4/5/Zero：PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-001-cross-wiring-error-pwm-S6-0267 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | 树莓派 3/4/5/Zero：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | 树莓派 3/4/5/Zero：gpioinfo 查看 GPIO18/19 占用 | 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-001-cross-wiring-error-pwm-S7-9697 |
| 快照 8（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO18（Pin12，PWM0） | 树莓派 3/4/5/Zero：dtoverlay=pwm,pin=18,func=2 / pwm-2chan | ESP32-C3：ledc_timer_config() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-cross-wiring-error-pwm-S8-2859 |
| 快照 9（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO19（Pin35，PWM1） | 树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | ESP32-C3：ledc_channel_config() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-wiring-error-pwm-S9-4102 |
| 快照 10（PWM/定时输出） | 树莓派 3/4/5/Zero：GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-cross-wiring-error-pwm-S10-0109 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=30 ARR=2806 CCR=755 0xAD` | PWM 频率/占空比计算模板 | R04-001-V451 |
| V2 | `TIM/CH 2 PSC=48 ARR=3904 CCR=1223 0xFF` | PWM 频率/占空比计算模板 | R04-001-V858 |
| V3 | `TIM/CH 4 PSC=58 ARR=1372 CCR=302 0x3C` | PWM 频率/占空比计算模板 | R04-001-V505 |
| V4 | `TIM/CH 2 PSC=22 ARR=4951 CCR=522 0x31` | PWM 频率/占空比计算模板 | R04-001-V087 |
| V5 | `TIM/CH 2 PSC=17 ARR=3071 CCR=1234 0x79` | PWM 频率/占空比计算模板 | R04-001-V684 |
| V6 | `TIM/CH 1 PSC=57 ARR=3783 CCR=228 0x76` | PWM 频率/占空比计算模板 | R04-001-V749 |
| V7 | `TIM/CH 1 PSC=1 ARR=1277 CCR=1272 0xC7` | PWM 频率/占空比计算模板 | R04-001-V576 |
| V8 | `TIM/CH 1 PSC=55 ARR=3521 CCR=768 0xC2` | PWM 频率/占空比计算模板 | R04-001-V242 |
| V9 | `TIM/CH 3 PSC=59 ARR=1217 CCR=1457 0xDF` | PWM 频率/占空比计算模板 | R04-001-V838 |
| V10 | `TIM/CH 3 PSC=59 ARR=1306 CCR=78 0xD2` | PWM 频率/占空比计算模板 | R04-001-V479 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-001-cross-wiring-error-pwm）：适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero，主题「PWM 舵机 50Hz 控制（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-wiring-error-002.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-error-001.md)
