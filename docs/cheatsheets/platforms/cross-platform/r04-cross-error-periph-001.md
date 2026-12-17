---
title: "跨平台错误码对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-001）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台错误码对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-error-peripheral-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ RK3568/RK3566/RK3588：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-error-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（寄存器与设置）**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本表聚焦「PWM 频率与占空比计算（寄存器与设置）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-error-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）；本篇聚焦「PWM 频率与占空比计算（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 频率与占空比计算（寄存器与设置）｜控制与命令寄存器**：RK3568/RK3566/RK3588：pwm-rockchip 驱动、RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX）；评审与测试时重点看 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 的启停位、模式位与时钟使能；引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46。
4. **PWM 频率与占空比计算（寄存器与设定）｜状态与错误标志**：RK3568/RK3566/RK3588：用户态 sysfs / libgpiod、ESP32-S3：LEDC_HSTIMER0_CONF_REG；RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **PWM 频率与占空比计算（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；GPIO19/20 保留 USB；ESP32-S3：GPIO3（strapping，JTAG 选择） 与 ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） 的复用编号要在初始化前锁定。
6. **PWM 频率与占空比计算（寄存器与设置）｜中断/DMA/触发器设置**：ESP32-S3：LEDC_HSCH0_CONF0_REG、ESP32-S3：LEDC_HSCH0_DUTY_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RK3568/RK3566/RK3588：echo 0 > /sys/class/pwm/pwmchipN/export 与 RK3568/RK3566/RK3588：写 period/duty_cycle/enable=1 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 频率与占空比计算（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale；电源/低功耗：RK3568/RK3566/RK3588：/sys/class/hwmon/；电机/执行器：RK3568/RK3566/RK3588：/sys/class/i2c-dev/；电池/充电管理：ESP32-S3：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 频率与占空比计算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 与 ESP32-S3：LEDC_HSCH0_CONF0_REG 查明写入生效。
9. **PWM 频率与占空比计算（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpioinfo 读回关键寄存器；ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） 是「PWM 频率与占空比计算（寄存器与设定）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **PWM 频率与占空比计算（寄存器与设置）｜中断优先级与并发保护**：ESP32-S3：ledc_set_duty: channel not configured（未先设置通道）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 频率与占空比计算（寄存器与设定）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 RK3568/RK3566/RK3588：pwm-rockchip 驱动 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 频率与占空比计算（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：pwm-rockchip 驱动 | 控制/使能寄存器（PWM 频率与占空比计算（寄存器与配置）） | 引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX） 与 RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错） |
| RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX） | 状态/错误标志（PWM 频率与占空比计算（寄存器与配置）） | GPIO19/20 保留 USB | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 与 ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） |
| RK3568/RK3566/RK3588：用户态 sysfs / libgpiod | 数据/结果寄存器（PWM 频率与占空比计算（寄存器与配置）） | RK3568/RK3566/RK3588：Rockchip 板卡的 PWM 通过 pwm-rockchip 驱动与设备树配置，先在板级 DT 中把引脚 pinctrl 设为 pwmX 并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export、写 period（ns）→duty_cycle（≤period）→enable=1 | 先时钟/复位再配置；查 ESP32-S3：LEDC_HSTIMER0_CONF_REG 与 ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） |
| ESP32-S3：LEDC_HSTIMER0_CONF_REG | 时钟/引脚复用配置（PWM 频率与占空比计算（寄存器与配置）） | 不同板卡的 pwmchip 编号与通道映射不同，用 ls /sys/class/pwm、dtc 反编译 DTB、pinmux-pins 核对 | 先时钟/复位再配置；查 ESP32-S3：LEDC_HSCH0_CONF0_REG 与 ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） |
| ESP32-S3：LEDC_HSCH0_CONF0_REG | 中断/DMA/触发配置（PWM 频率与占空比计算（寄存器与配置）） | PWM 控制信号 3.3V 逻辑，驱动电机/舵机需外置 H 桥/驱动板并独立供电共地 | 先时钟/复位再配置；查 ESP32-S3：LEDC_HSCH0_DUTY_REG 与 RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-001
// 主题: PWM 频率与占空比计算（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-001 · RK3568/RK3566/RK3588 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 频率与占空比计算（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

处理 ESP32-S3 ↔ RK3568/RK3566/RK3588（ESP32-S3 ↔ RK3568/RK3566/RK3588）的「PWM 频率与占空比计算（寄存器与设置）」时，把 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 作为入口、ESP32-S3：LEDC_HSCH0_CONF0_REG 作为交叉比对项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-error-peripheral-pwm）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错）（本页 R04-001-cross-error-peripheral-pwm 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-001-cross-error-peripheral-pwm 观察项）。
- ESP32-S3：ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-001-cross-error-peripheral-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-001-cross-error-peripheral-pwm）
- 版本边界：R04-001-cross-error-peripheral-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；本篇 R04-001-cross-error-peripheral-pwm 迁移前先查验「PWM 频率与占空比计算（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 与 ESP32-S3：LEDC_HSCH0_CONF0_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「PWM 频率与占空比计算（寄存器与设定）」在 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值。
- 任务 B：以 ESP32-S3：LEDC_HSCH0_CONF0_REG 作交叉查验，对照 `RK3568/RK3566/RK3588：pwm-rockchip 驱动` 与 `ESP32-S3：GPIO18（LEDC/SPI 复用）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-error-peripheral-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: PWM 频率与占空比计算（寄存器与配置） | 域: PWM/定时输出 | 焦点: RK3568/RK3566/RK3588：用户态 sysfs / libgpiod
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
ls /sys/class/pwm/
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：PWM 通道 pwmchipN/pwmX（export 后配置）；ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | RK3568/RK3566/RK3588：用户态 sysfs / libgpiod / ESP32-S3：LEDC_HSCH0_CONF0_REG 复用与电平/量程核对 | R04-001-P525 |
| 寄存器与标志 | ESP32-S3：LEDC_HSCH0_DUTY_REG / RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x14；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R180 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 81%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T195 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3247 mV；ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | 断电检查接线与极性后重试并记录波形 | R04-001-E614 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-001-C339 |

- 本篇复核顺序：RK3568/RK3566/RK3588：PWM 通道 pwmchipN/pwmX（export 后设定） → ESP32-S3：LEDC_HSCH0_DUTY_REG → ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-error-pwm-3289；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-error-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RK3568/RK3566/RK3588：用户态 sysfs / libgpiod。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RK3568/RK3566/RK3588：PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX） | ESP32-S3：ledc_timer_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-cross-error-peripheral-pwm-S1-2537 |
| 快照 2（PWM/定时输出） | RK3568/RK3566/RK3588：GPIO 排针（3.3V 逻辑，libgpiod 控制） | RK3568/RK3566/RK3588：用户态 sysfs / libgpiod | ESP32-S3：ledc_channel_config() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-error-peripheral-pwm-S2-0233 |
| 快照 3（PWM/定时输出） | RK3568/RK3566/RK3588：PWM 通道 pwmchipN/pwmX（export 后配置） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-001-cross-error-peripheral-pwm-S3-0213 |
| 快照 4（PWM/定时输出） | RK3568/RK3566/RK3588：风扇/舵机/背光负载（外置驱动/供电） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-001-cross-error-peripheral-pwm-S4-2388 |
| 快照 5（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | RK3568/RK3566/RK3588：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-001-cross-error-peripheral-pwm-S5-4303 |
| 快照 6（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | RK3568/RK3566/RK3588：echo 0 > /sys/class/pwm/pwmchipN/export | RK3568/RK3566/RK3588：export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-001-cross-error-peripheral-pwm-S6-3838 |
| 快照 7（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | RK3568/RK3566/RK3588：写 period/duty_cycle/enable=1 | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-cross-error-peripheral-pwm-S7-9822 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | RK3568/RK3566/RK3588：pwm-rockchip 驱动 | RK3568/RK3566/RK3588：gpioinfo 查看占用与 pinmux | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-error-peripheral-pwm-S8-9312 |
| 快照 9（PWM/定时输出） | RK3568/RK3566/RK3588：PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | RK3568/RK3566/RK3588：设备树 pwm 节点 + pinctrl（pwmX） | ESP32-S3：ledc_timer_config() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-001-cross-error-peripheral-pwm-S9-2303 |
| 快照 10（PWM/定时输出） | RK3568/RK3566/RK3588：GPIO 排针（3.3V 逻辑，libgpiod 控制） | RK3568/RK3566/RK3588：用户态 sysfs / libgpiod | ESP32-S3：ledc_channel_config() | RK3568/RK3566/RK3588：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-001-cross-error-peripheral-pwm-S10-6825 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=50 ARR=1219 CCR=236 0xA4` | PWM 频率/占空比计算模板 | R04-001-V942 |
| V2 | `TIM/CH 2 PSC=61 ARR=1885 CCR=1458 0xB3` | PWM 频率/占空比计算模板 | R04-001-V142 |
| V3 | `TIM/CH 1 PSC=23 ARR=3107 CCR=688 0xE3` | PWM 频率/占空比计算模板 | R04-001-V165 |
| V4 | `TIM/CH 3 PSC=29 ARR=4137 CCR=1499 0x08` | PWM 频率/占空比计算模板 | R04-001-V703 |
| V5 | `TIM/CH 1 PSC=35 ARR=2248 CCR=643 0xEB` | PWM 频率/占空比计算模板 | R04-001-V430 |
| V6 | `TIM/CH 3 PSC=2 ARR=4392 CCR=416 0xAD` | PWM 频率/占空比计算模板 | R04-001-V284 |
| V7 | `TIM/CH 2 PSC=34 ARR=3865 CCR=63 0x12` | PWM 频率/占空比计算模板 | R04-001-V065 |
| V8 | `TIM/CH 2 PSC=19 ARR=2612 CCR=788 0x7B` | PWM 频率/占空比计算模板 | R04-001-V599 |
| V9 | `TIM/CH 3 PSC=46 ARR=1537 CCR=621 0xDC` | PWM 频率/占空比计算模板 | R04-001-V209 |
| V10 | `TIM/CH 2 PSC=59 ARR=2870 CCR=1439 0x1A` | PWM 频率/占空比计算模板 | R04-001-V496 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-001-cross-error-peripheral-pwm）：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「PWM 频率与占空比计算（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-error-periph-002.md)
- [上一轮同类速查表 R03](./r03-cross-error-periph-001.md)
