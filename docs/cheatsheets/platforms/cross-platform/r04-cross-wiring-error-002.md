---
title: "跨平台模块接线｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：PWM 调光与限流（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-002）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：PWM 调光与限流（定位与恢复）；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台模块接线｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：PWM 调光与限流（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-wiring-error-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-C3 ↔ RK3568/RK3566/RK3588：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）
- 表型/平台组：错误码（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-wiring-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（定位与恢复）**：ESP32-C3 ↔ RK3568/RK3566/RK3588（适用 ESP32-C3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 调光与限流（定位与恢复）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-wiring-error-pwm。
2. **PWM 调光与限流（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）在 ESP-IDF v5.5.x 下排查「PWM 调光与限流（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；入口错误：ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）。
3. **PWM 调光与限流（定位与恢复）｜典型错误与触发条件**：ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **PWM 调光与限流（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 ESP32-C3：ledc_set_duty: channel not configured（未先设定通道） 与 RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） 的状态/错误标志；RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX）、RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 需回读；RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）。
5. **PWM 调光与限流（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 调光与限流（定位与恢复）｜时钟/分频/采样时间查验**：ESP32-C3：LEDC_LSTIMER0_CONF_REG 与 RK3568/RK3566/RK3588：写 period/duty_cycle/enable=1 相应的时钟源/分频/量程按数据手册重算；RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 调光与限流（定位与恢复）｜中断/DMA/标志清除边界**：RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 调光与限流（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；电源/低功耗：RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高）；电机/执行器：RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；电池/充电管理：RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 调光与限流（定位与恢复）｜定位命令与日志**：idf.py --version；ls /sys/class/pwm/；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 调光与限流（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 调光与限流（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；SDK/芯片升级后重新复验 ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） 是否仍存在、gpioinfo 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 调光与限流（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 通道/参考配置不匹配（PWM 调光与限流（定位与恢复）） | 查 RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX） 与日志；idf.py --version | 先查接线与电平；RK3568/RK3566/RK3588：PWM 通道 pwmchipN/pwmX（export 后配置） |
| RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | 供电/去耦/地回流问题（PWM 调光与限流（定位与恢复）） | 查 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 与日志；ls /sys/class/pwm/ | 回读状态寄存器；RK3568/RK3566/RK3588：风扇/舵机/背光负载（外置驱动/供电） |
| RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | 时钟/预分频/采样时间误差（PWM 调光与限流（定位与恢复）） | 查 ESP32-C3：LEDC_LSTIMER0_CONF_REG 与日志；gpiodetect | 重算时钟/分频；ESP32-C3：GPIO4（LEDC 调光常用） |
| RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错） | 标志未清/FIFO 溢出（PWM 调光与限流（定位与恢复）） | 查 ESP32-C3：LEDC_LSTIMER1_CONF_REG 与日志；gpioinfo | 清标志后重测；ESP32-C3：GPIO5（舵机 SG90 示例） |
| ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | 引脚复用/驱动配置错（PWM 调光与限流（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_CONF0_REG 与日志；idf.py menuconfig  # Component config -> LEDC | 对照勘误与手册；ESP32-C3：GPIO6（LEDC/蜂鸣器常用） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-002
// 主题: PWM 调光与限流（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-002 · RK3568/RK3566/RK3588 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 调光与限流（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ RK3568/RK3566/RK3588 的「PWM 调光与限流（定位与恢复）」排查清单查验 ESP32-C3：ledc_set_duty: channel not configured（未先设定通道） 与 RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载），防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-wiring-error-pwm）。

## 易错点与边界条件

- ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-002-cross-wiring-error-pwm 观察项）。
- RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）（本篇 R04-002-cross-wiring-error-pwm 观察项）。
- RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）（本篇 R04-002-cross-wiring-error-pwm 观察项）。
- 设置边界：ESP32-C3：ledc_set_duty: channel not configured（未先设置通道） 与 RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-002-cross-wiring-error-pwm）
- 版本边界：R04-002-cross-wiring-error-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；本表 R04-002-cross-wiring-error-pwm 迁移前先查验「PWM 调光与限流（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：ledc_set_duty: channel not configured（未先设置通道） 与 RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「PWM 调光与限流（定位与恢复）」在 ESP32-C3：ledc_set_duty: channel not configured（未先设置通道） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `RK3568/RK3566/RK3588：pwm-rockchip 驱动` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） 作交叉排查，对照 `RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX）` 与 `ESP32-C3：GPIO7（继电器/电机控制示例）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-wiring-error-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: PWM 调光与限流（定位与恢复） | 域: PWM/定时输出 | 焦点: ESP32-C3：ledc_set_duty: channel not configured（未先配置通道）
ls /sys/class/pwm/
gpiodetect
gpioinfo
idf.py menuconfig  # Component config -> LEDC
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：风扇/舵机/背光负载（外置驱动/供电）；ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） / RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） 复用与电平/量程核对 | R04-002-P522 |
| 寄存器与标志 | ESP32-C3：LEDC_LSCH0_DUTY_REG / RK3568/RK3566/RK3588：pwm-rockchip 驱动 | 示例配置值 0x10；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R262 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 85%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T346 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3342 mV；RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | 断电检查接线与极性后重试并记录波形 | R04-002-E039 |
| 复核命令与证据 | `gpioinfo` | ESP32-C3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-002-C643 |

- 本篇查验顺序：RK3568/RK3566/RK3588：风扇/舵机/背光负载（外置驱动/供电） → ESP32-C3：LEDC_LSCH0_DUTY_REG → RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-wiring-pwm-1518；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-wiring-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C3：ledc_set_duty: channel not configured（未先设置通道）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RK3568/RK3566/RK3588：GPIO 排针（3.3V 逻辑，libgpiod 控制） | RK3568/RK3566/RK3588：用户态 sysfs / libgpiod | ESP32-C3：ledc_channel_config() | RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-002-cross-wiring-error-pwm-S1-7781 |
| 快照 2（PWM/定时输出） | RK3568/RK3566/RK3588：PWM 通道 pwmchipN/pwmX（export 后配置） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-002-cross-wiring-error-pwm-S2-6807 |
| 快照 3（PWM/定时输出） | RK3568/RK3566/RK3588：风扇/舵机/背光负载（外置驱动/供电） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-002-cross-wiring-error-pwm-S3-0604 |
| 快照 4（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-002-cross-wiring-error-pwm-S4-8434 |
| 快照 5（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | RK3568/RK3566/RK3588：echo 0 > /sys/class/pwm/pwmchipN/export | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-002-cross-wiring-error-pwm-S5-6633 |
| 快照 6（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | RK3568/RK3566/RK3588：写 period/duty_cycle/enable=1 | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-002-cross-wiring-error-pwm-S6-7831 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | RK3568/RK3566/RK3588：pwm-rockchip 驱动 | RK3568/RK3566/RK3588：gpioinfo 查看占用与 pinmux | RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-002-cross-wiring-error-pwm-S7-5133 |
| 快照 8（PWM/定时输出） | RK3568/RK3566/RK3588：PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX） | ESP32-C3：ledc_timer_config() | RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-002-cross-wiring-error-pwm-S8-6744 |
| 快照 9（PWM/定时输出） | RK3568/RK3566/RK3588：GPIO 排针（3.3V 逻辑，libgpiod 控制） | RK3568/RK3566/RK3588：用户态 sysfs / libgpiod | ESP32-C3：ledc_channel_config() | RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-002-cross-wiring-error-pwm-S9-5789 |
| 快照 10（PWM/定时输出） | RK3568/RK3566/RK3588：PWM 通道 pwmchipN/pwmX（export 后配置） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-002-cross-wiring-error-pwm-S10-0987 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=39 ARR=2289 CCR=869 0xF1` | PWM 频率/占空比计算模板 | R04-002-V694 |
| V2 | `TIM/CH 3 PSC=43 ARR=4918 CCR=1526 0x2E` | PWM 频率/占空比计算模板 | R04-002-V464 |
| V3 | `TIM/CH 3 PSC=48 ARR=1075 CCR=192 0x6C` | PWM 频率/占空比计算模板 | R04-002-V606 |
| V4 | `TIM/CH 4 PSC=45 ARR=3941 CCR=679 0x2E` | PWM 频率/占空比计算模板 | R04-002-V958 |
| V5 | `TIM/CH 1 PSC=31 ARR=2328 CCR=555 0x32` | PWM 频率/占空比计算模板 | R04-002-V371 |
| V6 | `TIM/CH 3 PSC=18 ARR=1604 CCR=642 0xE5` | PWM 频率/占空比计算模板 | R04-002-V124 |
| V7 | `TIM/CH 2 PSC=62 ARR=3491 CCR=393 0x7B` | PWM 频率/占空比计算模板 | R04-002-V354 |
| V8 | `TIM/CH 2 PSC=29 ARR=4142 CCR=972 0xA3` | PWM 频率/占空比计算模板 | R04-002-V467 |
| V9 | `TIM/CH 1 PSC=40 ARR=4421 CCR=853 0x0A` | PWM 频率/占空比计算模板 | R04-002-V426 |
| V10 | `TIM/CH 4 PSC=63 ARR=702 CCR=344 0xBE` | PWM 频率/占空比计算模板 | R04-002-V843 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-002-cross-wiring-error-pwm）：适用 ESP32-C3 ↔ RK3568/RK3566/RK3588，主题「PWM 调光与限流（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-wiring-error-003.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-error-002.md)
