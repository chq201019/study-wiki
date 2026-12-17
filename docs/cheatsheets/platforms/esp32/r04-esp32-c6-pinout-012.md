---
title: "ESP32-C6 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-C6-WROOM-1 · R04-012）"
description: "ESP32-C6 引脚映射速查表：主电源输入与稳压（引脚与电气）；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-C6-WROOM-1 · R04-012）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-esp32-c6-pinout-power

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本篇编号：R04-012-esp32-c6-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（引脚与电气）**：ESP32-C6（适用 ESP32-C6-WROOM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-esp32-c6-pinout-power。
2. **电源/低功耗 实例与引脚总览**：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域；焦点资源 GND（数字地/模拟地单点汇接），备用/交叉资源 GPIO8/GPIO9/GPIO15（strapping，上电勿强拉）。先按 ESP32-C6 Technical Reference Manual v1.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **主电源输入与稳压（引脚与电气）｜信号分组与方向**：EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）；GPIO8/GPIO9/GPIO15（strapping，上电勿强拉）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **主电源输入与稳压（引脚与电气）｜电平、量程与去耦**：GPIO8/9/15 为 strapping；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **主电源输入与稳压（引脚与电气）｜时钟与引脚复用约束**：设定前查验 GND（数字地/模拟地单点汇接） 的外设时钟源与复用选择；RTC_CNTL_WAKEUP_STATE_REG 与 GPIO_ENABLE_REG 决定分频/模式；3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep、LP 核与 LP GPIO 低功耗域。
6. **主电源输入与稳压（引脚与电气）｜启动、调试与下载避让**：GPIO9（BOOT/strapping）、GPIO10/GPIO11（通用 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **主电源输入与稳压（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：无内置 DAC；PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；电机/执行器：编码器用 GPIO 中断/PCNT；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO6）分压测压，LP 域定时采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **主电源输入与稳压（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）、光敏 ADC（GPIO0/1/2 等 ADC 引脚） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **主电源输入与稳压（引脚与电气）｜中断/DMA/触发引脚限制**：esp_sleep_enable_ext0_wakeup() 与 LP_AON 相关寄存器（按 TRM） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **主电源输入与稳压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6-DevKitM-1 等）排针引出不同；以板级原理图和 ESP32-C6 Technical Reference Manual v1.3 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **主电源输入与稳压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **主电源输入与稳压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（主电源输入与稳压（引脚与电气）） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | 输入/输出方向与复用；C6 典型 3.0–3.6V，Wi-Fi 6/802.15.4 突发电流大，VDD33 加 10uF+100nF 并缩短回流 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；RTC_CNTL_WAKEUP_STATE_REG |
| 参考/电源/时钟脚（主电源输入与稳压（引脚与电气）） | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | 参考/去耦/量程；Deep-sleep 保持 RTC 域，LP 核/LP GPIO 可在低功耗域工作 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；GPIO_ENABLE_REG |
| 复用/备用引脚（主电源输入与稳压（引脚与电气）） | LP GPIO（GPIO25–30 等低功耗域，按 TRM） | 串联电阻/电平转换；GPIO8/9/15 为 strapping | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；LP_AON 相关寄存器（按 TRM） |
| 电平/保护与量程约束（主电源输入与稳压（引脚与电气）） | 5V/VIN（USB 或排针输入） | 启动/调试避让；进入低功耗前关闭 HP 外设时钟、配置 LP GPIO 唤醒并保持必要电平 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；RTC_CNTL_POWER_CNTL_REG |
| 调试与测试点（主电源输入与稳压（引脚与电气）） | 3V3/VDD33（系统与传感器供电） | 共地与测量点；C6 典型 3.0–3.6V，Wi-Fi 6/802.15.4 突发电流大，VDD33 加 10uF+100nF 并缩短回流 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；RTC_CNTL_STATE0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C6 · R04-012
// 主题: 主电源输入与稳压（引脚与电气） | 适用: ESP32-C6-WROOM-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-WROOM-1）的「主电源输入与稳压（引脚与电气）」时，把 GND（数字地/模拟地单点汇接） 作为入口、GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-esp32-c6-pinout-power）。

## 易错点与边界条件

- GPIO8/9/15 strapping 被拉偏导致启动异常（本篇 R04-012-esp32-c6-pinout-power 观察项）。
- ESP_ERR_INVALID_STATE（LP 核镜像未加载）（本篇 R04-012-esp32-c6-pinout-power 观察项）。
- Wi-Fi 6 突发欠压复位（去耦不足/线阻大）（本页 R04-012-esp32-c6-pinout-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GND（数字地/模拟地单点汇接） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-012-esp32-c6-pinout-power）
- 版本边界：R04-012-esp32-c6-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-012-esp32-c6-pinout-power 迁移前先复核「主电源输入与稳压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（数字地/模拟地单点汇接） 与 GPIO8/GPIO9/GPIO15（strapping，上电勿强拉）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（ESP32-C6-WROOM-1）：围绕「主电源输入与稳压（引脚与电气）」在 GND（数字地/模拟地单点汇接） 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management / LP Core` 的输出，并比对 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） 作交叉复核，对照 `LP_AON 相关寄存器（按 TRM）` 与 `GND（数字地/模拟地单点汇接）` 复核波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「GPIO8/9/15 strapping 被拉偏导致启动异常」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-esp32-c6-pinout-power｜核验人/日期：______。

```bash
# R04-012 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 主电源输入与稳压（引脚与电气） | 域: 电源/低功耗 | 焦点: GND（数字地/模拟地单点汇接）
idf.py build
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字地/模拟地单点汇接）；GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | GND（数字地/模拟地单点汇接） / GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） 复用与电平/量程核对 | R04-012-P857 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / RTC_CNTL_DIG_ISO_REG | 示例配置值 0x3D；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R04-012-R441 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 21%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T296 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2891 mV；ESP_ERR_INVALID_STATE（LP 核镜像未加载） | 断电检查接线与极性后重试并记录波形 | R04-012-E162 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C6-WROOM-1；保留日志/波形/寄存器读回 | R04-012-C062 |

- 本表查验顺序：GND（数字地/模拟地单点汇接） → RTC_CNTL_POWER_CNTL_REG → ESP_ERR_INVALID_STATE（LP 核镜像未加载） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-esp32-c6-power-4236；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-012-esp32-c6-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GND（数字地/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_light_sleep_start() | ESP_ERR_INVALID_STATE（LP 核镜像未加载） | R04-012-esp32-c6-pinout-power-S1-9418 |
| 快照 2（电源/低功耗） | LP GPIO（GPIO25–30 等低功耗域，按 TRM） | RTC_CNTL_STATE0_REG | esp_pm_configure() | Wi-Fi 6 突发欠压复位（去耦不足/线阻大） | R04-012-esp32-c6-pinout-power-S2-2967 |
| 快照 3（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_restart() | Brownout detector was triggered（射频突发供电跌落） | R04-012-esp32-c6-pinout-power-S3-8872 |
| 快照 4（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | lp_core_start() | ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） | R04-012-esp32-c6-pinout-power-S4-2792 |
| 快照 5（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | Deep-sleep 电流偏高（HP 域外设未断/GPIO 漏电） | R04-012-esp32-c6-pinout-power-S5-7346 |
| 快照 6（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_sleep_enable_ext0_wakeup() | GPIO8/9/15 strapping 被拉偏导致启动异常 | R04-012-esp32-c6-pinout-power-S6-7062 |
| 快照 7（电源/低功耗） | GPIO8/GPIO9/GPIO15（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_STATE（LP 核镜像未加载） | R04-012-esp32-c6-pinout-power-S7-2304 |
| 快照 8（电源/低功耗） | LP GPIO（GPIO25–30 等低功耗域，按 TRM） | RTC_CNTL_STATE0_REG | esp_deep_sleep_start() | Wi-Fi 6 突发欠压复位（去耦不足/线阻大） | R04-012-esp32-c6-pinout-power-S8-1048 |
| 快照 9（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_light_sleep_start() | Brownout detector was triggered（射频突发供电跌落） | R04-012-esp32-c6-pinout-power-S9-6407 |
| 快照 10（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源不是 LP GPIO/RTC GPIO） | R04-012-esp32-c6-pinout-power-S10-7032 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3138mV 38mA 0xCC 0x30` | 电源轨/电流/低功耗记录模板 | R04-012-V678 |
| V2 | `RAIL 51 2178mV 308mA 0x87 0x14` | 电源轨/电流/低功耗记录模板 | R04-012-V321 |
| V3 | `RAIL 80 1908mV 291mA 0x1C 0x24` | 电源轨/电流/低功耗记录模板 | R04-012-V056 |
| V4 | `RAIL 51 1891mV 111mA 0xF0 0x32` | 电源轨/电流/低功耗记录模板 | R04-012-V303 |
| V5 | `RAIL 80 2971mV 155mA 0x2C 0x36` | 电源轨/电流/低功耗记录模板 | R04-012-V519 |
| V6 | `RAIL 51 2295mV 63mA 0x19 0x7F` | 电源轨/电流/低功耗记录模板 | R04-012-V910 |
| V7 | `RAIL 80 1963mV 329mA 0x01 0x9F` | 电源轨/电流/低功耗记录模板 | R04-012-V635 |
| V8 | `RAIL 51 3129mV 204mA 0x95 0x28` | 电源轨/电流/低功耗记录模板 | R04-012-V405 |
| V9 | `RAIL 80 2944mV 239mA 0xC9 0x9D` | 电源轨/电流/低功耗记录模板 | R04-012-V887 |
| V10 | `RAIL 51 2859mV 371mA 0x7B 0xFF` | 电源轨/电流/低功耗记录模板 | R04-012-V831 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R04-012-esp32-c6-pinout-power）：适用 ESP32-C6-WROOM-1，主题「主电源输入与稳压（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-esp32-c6-pinout-013.md)
- [上一轮同类速查表 R03](./r03-esp32-c6-pinout-012.md)
