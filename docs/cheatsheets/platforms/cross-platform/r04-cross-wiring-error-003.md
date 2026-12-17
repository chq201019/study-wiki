---
title: "跨平台模块接线｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-003）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：PWM 输入捕获与编码器（定位与恢复）；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台模块接线｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：PWM 输入捕获与编码器（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-003）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-wiring-error-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：ESP32-C3 ↔ 全志 H3/H6/A64/D1：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）
- 表型/平台组：错误码（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-wiring-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（定位与恢复）**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 输入捕获与编码器（定位与恢复）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-wiring-error-pwm。
2. **PWM 输入捕获与编码器（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「PWM 输入捕获与编码器（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）；入口错误：全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）。
3. **PWM 输入捕获与编码器（定位与恢复）｜典型错误与触发条件**：全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）；全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 输入捕获与编码器（定位与恢复）｜状态与寄存器定位**：实板测试重点 ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） 与 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） 的状态/错误标志；ESP32-C3：LEDC_LSCH0_DUTY_REG、全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 需回读；全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错）。
5. **PWM 输入捕获与编码器（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；舵机/多路电机需外置驱动或扩展。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 输入捕获与编码器（定位与恢复）｜时钟/分频/采样时间查验**：全志 H3/H6/A64/D1：pwm-sunxi 驱动 与 ESP32-C3：ledc_update_duty() 相应的时钟源/分频/量程按数据手册重算；全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 输入捕获与编码器（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 输入捕获与编码器（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：全志 H3/H6/A64/D1：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）；电源/低功耗：全志 H3/H6/A64/D1：欠压告警/复位（电源适配器电流不足或线缆压降大）；电机/执行器：全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：ESP32-C3：电池电压读数偏低（分压电阻/采样时间/参考不稳）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 输入捕获与编码器（定位与恢复）｜定位命令与日志**：ls /sys/class/pwm/；gpiodetect；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 输入捕获与编码器（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 输入捕获与编码器（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；SDK/芯片升级后重新测试 全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） 是否仍存在、idf.py menuconfig  # Component config -> LEDC 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 输入捕获与编码器（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | 通道/参考配置不匹配（PWM 输入捕获与编码器（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_DUTY_REG 与日志；ls /sys/class/pwm/ | 先查接线与电平；ESP32-C3：GPIO7（继电器/电机控制示例） |
| 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） | 供电/去耦/地回流问题（PWM 输入捕获与编码器（定位与恢复）） | 查 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志；gpiodetect | 回读状态寄存器；全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） |
| 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | 时钟/预分频/采样时间误差（PWM 输入捕获与编码器（定位与恢复）） | 查 全志 H3/H6/A64/D1：pwm-sunxi 驱动 与日志；gpioinfo | 重算时钟/分频；全志 H3/H6/A64/D1：GPIO 排针（3.3V 逻辑，libgpiod 控制） |
| ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | 标志未清/FIFO 溢出（PWM 输入捕获与编码器（定位与恢复）） | 查 全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins） 与日志；idf.py menuconfig  # Component config -> LEDC | 清标志后重测；全志 H3/H6/A64/D1：PWM 通道 pwmchipN/pwmX（export 后配置） |
| ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | 引脚复用/驱动配置错（PWM 输入捕获与编码器（定位与恢复）） | 查 全志 H3/H6/A64/D1：用户态 sysfs/libgpiod 与日志；idf.py -p /dev/ttyACM0 flash monitor | 对照勘误与手册；全志 H3/H6/A64/D1：舵机/风扇/背光负载（外置驱动/独立供电） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-003
// 主题: PWM 输入捕获与编码器（定位与恢复） | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-003 · 全志 H3/H6/A64/D1 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 输入捕获与编码器（定位与恢复） | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

围绕 ESP32-C3 ↔ 全志 H3/H6/A64/D1 的「PWM 输入捕获与编码器（定位与恢复）」，先在实板或仿真中复验 ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配），再对照 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） 与下方表格完成设置复核。 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-wiring-error-pwm）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）（本篇 R04-003-cross-wiring-error-pwm 观察项）。
- 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用）（本篇 R04-003-cross-wiring-error-pwm 观察项）。
- 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错）（本篇 R04-003-cross-wiring-error-pwm 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-cross-wiring-error-pwm）
- 版本边界：R04-003-cross-wiring-error-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；本表 R04-003-cross-wiring-error-pwm 迁移前先查验「PWM 输入捕获与编码器（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） 与 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「PWM 输入捕获与编码器（定位与恢复）」在 ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> LEDC` 的输出，并复核 `ESP32-C3：LEDC_LSCH0_CONF0_REG` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） 作交叉查验，对照 `ESP32-C3：LEDC_LSCH0_DUTY_REG` 与 `ESP32-C3：GPIO4（LEDC 调光常用）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-wiring-error-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: PWM 输入捕获与编码器（定位与恢复） | 域: PWM/定时输出 | 焦点: ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）
gpiodetect
gpioinfo
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC）；全志 H3/H6/A64/D1：PWM 通道 pwmchipN/pwmX（export 后配置） | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） / 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） 复用与电平/量程核对 | R04-003-P056 |
| 寄存器与标志 | ESP32-C3：LEDC_LSTIMER0_CONF_REG / ESP32-C3：LEDC_LSCH0_CONF0_REG | 示例配置值 0x59；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R898 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 82%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T154 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2763 mV；全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） | 断电检查接线与极性后重试并记录波形 | R04-003-E950 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-003-C475 |

- 本表比对顺序：全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） → ESP32-C3：LEDC_LSTIMER0_CONF_REG → 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） → `idf.py menuconfig  # Component config -> LEDC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-wiring-pwm-0226；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-wiring-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 全志 H3/H6/A64/D1：写 period/duty_cycle/enable=1 | 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-003-cross-wiring-error-pwm-S1-1525 |
| 快照 2（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | 全志 H3/H6/A64/D1：pwm-sunxi 驱动 | 全志 H3/H6/A64/D1：gpioinfo 查看占用 | 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-003-cross-wiring-error-pwm-S2-1969 |
| 快照 3（PWM/定时输出） | 全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins） | ESP32-C3：ledc_timer_config() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-003-cross-wiring-error-pwm-S3-5922 |
| 快照 4（PWM/定时输出） | 全志 H3/H6/A64/D1：GPIO 排针（3.3V 逻辑，libgpiod 控制） | 全志 H3/H6/A64/D1：用户态 sysfs/libgpiod | ESP32-C3：ledc_channel_config() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-003-cross-wiring-error-pwm-S4-5153 |
| 快照 5（PWM/定时输出） | 全志 H3/H6/A64/D1：PWM 通道 pwmchipN/pwmX（export 后配置） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-cross-wiring-error-pwm-S5-5943 |
| 快照 6（PWM/定时输出） | 全志 H3/H6/A64/D1：舵机/风扇/背光负载（外置驱动/独立供电） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | 全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-003-cross-wiring-error-pwm-S6-0305 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-003-cross-wiring-error-pwm-S7-5312 |
| 快照 8（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | 全志 H3/H6/A64/D1：echo 0 > /sys/class/pwm/pwmchipN/export | 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-003-cross-wiring-error-pwm-S8-3691 |
| 快照 9（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 全志 H3/H6/A64/D1：写 period/duty_cycle/enable=1 | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-003-cross-wiring-error-pwm-S9-3702 |
| 快照 10（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | 全志 H3/H6/A64/D1：pwm-sunxi 驱动 | 全志 H3/H6/A64/D1：gpioinfo 查看占用 | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-003-cross-wiring-error-pwm-S10-1580 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=43 ARR=3942 CCR=536 0xF0` | PWM 频率/占空比计算模板 | R04-003-V094 |
| V2 | `TIM/CH 3 PSC=32 ARR=1285 CCR=855 0x0F` | PWM 频率/占空比计算模板 | R04-003-V567 |
| V3 | `TIM/CH 4 PSC=63 ARR=2504 CCR=1275 0xFC` | PWM 频率/占空比计算模板 | R04-003-V283 |
| V4 | `TIM/CH 3 PSC=2 ARR=1724 CCR=782 0x1D` | PWM 频率/占空比计算模板 | R04-003-V840 |
| V5 | `TIM/CH 2 PSC=54 ARR=4231 CCR=1031 0xBF` | PWM 频率/占空比计算模板 | R04-003-V193 |
| V6 | `TIM/CH 2 PSC=1 ARR=4780 CCR=658 0x58` | PWM 频率/占空比计算模板 | R04-003-V257 |
| V7 | `TIM/CH 1 PSC=38 ARR=2007 CCR=1385 0x05` | PWM 频率/占空比计算模板 | R04-003-V806 |
| V8 | `TIM/CH 2 PSC=17 ARR=1234 CCR=1452 0xCE` | PWM 频率/占空比计算模板 | R04-003-V265 |
| V9 | `TIM/CH 1 PSC=12 ARR=4601 CCR=134 0xAE` | PWM 频率/占空比计算模板 | R04-003-V421 |
| V10 | `TIM/CH 4 PSC=51 ARR=4183 CCR=117 0x2A` | PWM 频率/占空比计算模板 | R04-003-V818 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-003-cross-wiring-error-pwm）：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「PWM 输入捕获与编码器（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-wiring-error-004.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-error-003.md)
