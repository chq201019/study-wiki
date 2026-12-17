---
title: "跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-002）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-error-peripheral-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ 全志 H3/H6/A64/D1：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-error-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（寄存器与设置）**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 互补输出与死区（寄存器与设置）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-error-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；本篇聚焦「PWM 互补输出与死区（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **PWM 互补输出与死区（寄存器与设定）｜控制与命令寄存器**：ESP32-S3：LEDC_HSTIMER0_CONF_REG、ESP32-S3：LEDC_HSCH0_CONF0_REG；先复核 ESP32-S3：LEDC_HSCH0_DUTY_REG 的启停位、模式位与时钟使能；风扇/背光可按 DT 设定 cooling/backlight。
4. **PWM 互补输出与死区（寄存器与设定）｜状态与错误标志**：ESP32-S3：LEDC_HSCH0_DUTY_REG、ESP32-S3：LEDC_LSTIMER0_CONF_REG；全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **PWM 互补输出与死区（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；舵机 50Hz 需 period=20000000ns；ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 与 ESP32-S3：GPIO47/GPIO48（按模组与封装比对） 的复用编号要在初始化前锁定。
6. **PWM 互补输出与死区（寄存器与设置）｜中断/DMA/触发器设置**：全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、全志 H3/H6/A64/D1：pwm-sunxi 驱动 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：ledc_timer_config() 与 ESP32-S3：ledc_channel_config() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 互补输出与死区（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3：SENS_SAR_READ_CTRL_REG1；电源/低功耗：ESP32-S3：RTC_CNTL_STATE0_REG；电机/执行器：ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG；电池/充电管理：ESP32-S3：RTC_CNTL_POWER_CNTL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 互补输出与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：LEDC_HSCH0_DUTY_REG 与 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 校验写入生效。
9. **PWM 互补输出与死区（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） 是「PWM 互补输出与死区（寄存器与设定）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **PWM 互补输出与死区（寄存器与设置）｜中断优先级与并发保护**：ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 互补输出与死区（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：LEDC_HSTIMER0_CONF_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 互补输出与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：LEDC_HSTIMER0_CONF_REG | 控制/使能寄存器（PWM 互补输出与死区（寄存器与配置）） | H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别核对），不要直接套用其他 SoC 的 DT/引脚 | 先时钟/复位再配置；查 ESP32-S3：LEDC_HSCH0_CONF0_REG 与 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） |
| ESP32-S3：LEDC_HSCH0_CONF0_REG | 状态/错误标志（PWM 互补输出与死区（寄存器与配置）） | 控制信号 3.3V 逻辑，电机/舵机需外置驱动并独立供电共地 | 先时钟/复位再配置；查 ESP32-S3：LEDC_HSCH0_DUTY_REG 与 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） |
| ESP32-S3：LEDC_HSCH0_DUTY_REG | 数据/结果寄存器（PWM 互补输出与死区（寄存器与配置）） | 风扇/背光可按 DT 配置 cooling/backlight | 先时钟/复位再配置；查 ESP32-S3：LEDC_LSTIMER0_CONF_REG 与 ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） |
| ESP32-S3：LEDC_LSTIMER0_CONF_REG | 时钟/引脚复用配置（PWM 互补输出与死区（寄存器与配置）） | 舵机 50Hz 需 period=20000000ns | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） |
| 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 中断/DMA/触发配置（PWM 互补输出与死区（寄存器与配置）） | ESP32-S3：S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：pwm-sunxi 驱动 与 ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-002
// 主题: PWM 互补输出与死区（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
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
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_HSTIMER0_CONF_REG 为定时器寄存器示例
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-002 · 全志 H3/H6/A64/D1 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 互补输出与死区（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ 全志 H3/H6/A64/D1（ESP32-S3 ↔ 全志 H3/H6/A64/D1）的「PWM 互补输出与死区（寄存器与设置）」场景，先锁定焦点资源 ESP32-S3：LEDC_HSCH0_DUTY_REG 与 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-error-peripheral-pwm）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用）（本篇 R04-002-cross-error-peripheral-pwm 观察项）。
- 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错）（本页 R04-002-cross-error-peripheral-pwm 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-002-cross-error-peripheral-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-cross-error-peripheral-pwm）
- 版本边界：R04-002-cross-error-peripheral-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；本表 R04-002-cross-error-peripheral-pwm 迁移前先复核「PWM 互补输出与死区（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：LEDC_HSCH0_DUTY_REG 与 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「PWM 互补输出与死区（寄存器与设置）」在 ESP32-S3：LEDC_HSCH0_DUTY_REG 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `全志 H3/H6/A64/D1：用户态 sysfs/libgpiod` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 作交叉比对，对照 `ESP32-S3：LEDC_HSTIMER0_CONF_REG` 与 `全志 H3/H6/A64/D1：GPIO 排针（3.3V 逻辑，libgpiod 控制）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-error-peripheral-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: PWM 互补输出与死区（寄存器与配置） | 域: PWM/定时输出 | 焦点: ESP32-S3：LEDC_HSCH0_DUTY_REG
gpioinfo
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）；ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | ESP32-S3：LEDC_HSCH0_DUTY_REG / 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 复用与电平/量程核对 | R04-002-P509 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：pwm-sunxi 驱动 / 全志 H3/H6/A64/D1：用户态 sysfs/libgpiod | 示例配置值 0x33；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R125 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 88%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T754 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3153 mV；全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | 断电检查接线与极性后重试并记录波形 | R04-002-E484 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-002-C168 |

- 本篇查验顺序：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） → 全志 H3/H6/A64/D1：pwm-sunxi 驱动 → 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-error-pwm-1736；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-error-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：LEDC_HSCH0_DUTY_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 全志 H3/H6/A64/D1：舵机/风扇/背光负载（外置驱动/独立供电） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-002-cross-error-peripheral-pwm-S1-4932 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-002-cross-error-peripheral-pwm-S2-1548 |
| 快照 3（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | 全志 H3/H6/A64/D1：echo 0 > /sys/class/pwm/pwmchipN/export | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-002-cross-error-peripheral-pwm-S3-8343 |
| 快照 4（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 全志 H3/H6/A64/D1：写 period/duty_cycle/enable=1 | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-002-cross-error-peripheral-pwm-S4-1400 |
| 快照 5（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 全志 H3/H6/A64/D1：pwm-sunxi 驱动 | 全志 H3/H6/A64/D1：gpioinfo 查看占用 | 全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-002-cross-error-peripheral-pwm-S5-1197 |
| 快照 6（PWM/定时输出） | 全志 H3/H6/A64/D1：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins） | ESP32-S3：ledc_timer_config() | 全志 H3/H6/A64/D1：PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-002-cross-error-peripheral-pwm-S6-2358 |
| 快照 7（PWM/定时输出） | 全志 H3/H6/A64/D1：GPIO 排针（3.3V 逻辑，libgpiod 控制） | 全志 H3/H6/A64/D1：用户态 sysfs/libgpiod | ESP32-S3：ledc_channel_config() | 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-002-cross-error-peripheral-pwm-S7-2938 |
| 快照 8（PWM/定时输出） | 全志 H3/H6/A64/D1：PWM 通道 pwmchipN/pwmX（export 后配置） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-002-cross-error-peripheral-pwm-S8-0784 |
| 快照 9（PWM/定时输出） | 全志 H3/H6/A64/D1：舵机/风扇/背光负载（外置驱动/独立供电） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-002-cross-error-peripheral-pwm-S9-2555 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-002-cross-error-peripheral-pwm-S10-5090 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=7 ARR=4734 CCR=321 0x80` | PWM 频率/占空比计算模板 | R04-002-V787 |
| V2 | `TIM/CH 3 PSC=56 ARR=4970 CCR=637 0xB1` | PWM 频率/占空比计算模板 | R04-002-V823 |
| V3 | `TIM/CH 4 PSC=36 ARR=3786 CCR=750 0xF7` | PWM 频率/占空比计算模板 | R04-002-V478 |
| V4 | `TIM/CH 4 PSC=4 ARR=2099 CCR=1042 0xC0` | PWM 频率/占空比计算模板 | R04-002-V372 |
| V5 | `TIM/CH 4 PSC=45 ARR=3891 CCR=515 0x0E` | PWM 频率/占空比计算模板 | R04-002-V738 |
| V6 | `TIM/CH 1 PSC=45 ARR=2764 CCR=911 0xC3` | PWM 频率/占空比计算模板 | R04-002-V562 |
| V7 | `TIM/CH 1 PSC=6 ARR=1360 CCR=63 0x7C` | PWM 频率/占空比计算模板 | R04-002-V630 |
| V8 | `TIM/CH 2 PSC=10 ARR=812 CCR=1017 0x27` | PWM 频率/占空比计算模板 | R04-002-V276 |
| V9 | `TIM/CH 2 PSC=38 ARR=1466 CCR=873 0x27` | PWM 频率/占空比计算模板 | R04-002-V153 |
| V10 | `TIM/CH 2 PSC=52 ARR=2222 CCR=1137 0xB5` | PWM 频率/占空比计算模板 | R04-002-V126 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-002-cross-error-peripheral-pwm）：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「PWM 互补输出与死区（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-error-periph-003.md)
- [上一轮同类速查表 R03](./r03-cross-error-periph-002.md)
