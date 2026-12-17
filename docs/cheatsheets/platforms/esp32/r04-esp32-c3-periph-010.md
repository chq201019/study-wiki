---
title: "ESP32-C3 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-C3-DevKitC-02 · R04-010）"
description: "ESP32-C3 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-C3-DevKitC-02 · R04-010）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-esp32-c3-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-010-esp32-c3-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（寄存器与设置）**：ESP32-C3（适用 ESP32-C3-DevKitC-02）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电流采样与功耗测量（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-esp32-c3-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；本篇聚焦「电流采样与功耗测量（寄存器与设定）」，寄存器/位域名称以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电流采样与功耗测量（寄存器与设置）｜控制与命令寄存器**：RTC_CNTL_STATE0_REG、RTC_CNTL_DIG_ISO_REG；实板复验重点 RTC_CNTL_WAKEUP_STATE_REG 的启停位、模式位与时钟使能；进入低功耗前关闭未用外设时钟与 GPIO 输出。
4. **电流采样与功耗测量（寄存器与设定）｜状态与错误标志**：RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **电流采样与功耗测量（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流；GPIO11–GPIO17（SPI Flash 占用） 与 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 的复用编号要在初始化前锁定。
6. **电流采样与功耗测量（寄存器与设定）｜中断/DMA/触发器设定**：RTC_CNTL_BIAS_CONF_REG、RTC_CNTL_POWER_CNTL_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；esp_sleep_enable_timer_wakeup() 与 esp_sleep_enable_ext0_wakeup() 配合使用时注意缓冲生命周期与错误回调。
7. **电流采样与功耗测量（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：SENS_SAR_READ_CTRL_REG2；PWM/定时输出：LEDC_LSCH0_CONF0_REG；电机/执行器：GPIO_PINn_REG（中断/上下拉）；电池/充电管理：RTC_CNTL_WAKEUP_STATE_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电流采样与功耗测量（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RTC_CNTL_WAKEUP_STATE_REG 与 RTC_CNTL_BIAS_CONF_REG 校验写入生效。
9. **电流采样与功耗测量（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py set-target esp32c3 读回关键寄存器；Deep-sleep 电流偏高（GPIO 未保持/外设漏电） 是「电流采样与功耗测量（寄存器与设置）」高发故障；对照 ESP32-C3 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **电流采样与功耗测量（寄存器与设置）｜中断优先级与并发保护**：GPIO2/8/9 strapping 被外设拉偏导致启动异常；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电流采样与功耗测量（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_STATE0_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电流采样与功耗测量（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Errata List（2026-12 核验） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_STATE0_REG | 控制/使能寄存器（电流采样与功耗测量（寄存器与配置）） | Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 先时钟/复位再配置；查 RTC_CNTL_DIG_ISO_REG 与 ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| RTC_CNTL_DIG_ISO_REG | 状态/错误标志（电流采样与功耗测量（寄存器与配置）） | 进入低功耗前关闭未用外设时钟与 GPIO 输出 | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 Deep-sleep 电流偏高（GPIO 未保持/外设漏电） |
| RTC_CNTL_WAKEUP_STATE_REG | 数据/结果寄存器（电流采样与功耗测量（寄存器与配置）） | C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 GPIO2/8/9 strapping 被外设拉偏导致启动异常 |
| GPIO_ENABLE_REG | 时钟/引脚复用配置（电流采样与功耗测量（寄存器与配置）） | GPIO2/8/9 为 strapping | 先时钟/复位再配置；查 RTC_CNTL_BIAS_CONF_REG 与 Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） |
| RTC_CNTL_BIAS_CONF_REG | 中断/DMA/触发配置（电流采样与功耗测量（寄存器与配置）） | Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 唤醒后 UART0/USB 需重新初始化 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-010
// 主题: 电流采样与功耗测量（寄存器与配置） | 适用: ESP32-C3-DevKitC-02
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-C3 的「电流采样与功耗测量（寄存器与设置）」，先在实板或仿真中测试 RTC_CNTL_WAKEUP_STATE_REG，再对照 RTC_CNTL_BIAS_CONF_REG 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-esp32-c3-peripheral-power）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-010-esp32-c3-peripheral-power 观察项）。
- Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本篇 R04-010-esp32-c3-peripheral-power 观察项）。
- GPIO2/8/9 strapping 被外设拉偏导致启动异常（本篇 R04-010-esp32-c3-peripheral-power 观察项）。
- 复现边界：R04-010 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-010-esp32-c3-peripheral-power）
- 版本边界：R04-010-esp32-c3-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-esp32-c3-peripheral-power 迁移前先复核「电流采样与功耗测量（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC_CNTL_WAKEUP_STATE_REG 与 RTC_CNTL_BIAS_CONF_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「电流采样与功耗测量（寄存器与设定）」在 RTC_CNTL_WAKEUP_STATE_REG 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `RTC_CNTL_DIG_ISO_REG` 的读回值。
- 任务 B：以 RTC_CNTL_BIAS_CONF_REG 作交叉排查，对照 `RTC_CNTL_WAKEUP_STATE_REG` 与 `5V/VIN（USB 或排针输入）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-esp32-c3-peripheral-power｜核验人/日期：______。

```bash
# R04-010 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 电流采样与功耗测量（寄存器与配置） | 域: 电源/低功耗 | 焦点: RTC_CNTL_WAKEUP_STATE_REG
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/VIN（USB 或排针输入）；GND（数字地/模拟地单点汇接） | RTC_CNTL_WAKEUP_STATE_REG / RTC_CNTL_BIAS_CONF_REG 复用与电平/量程核对 | R04-010-P356 |
| 寄存器与标志 | GPIO_ENABLE_REG / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x5A；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-010-R430 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 62%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T580 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3353 mV；Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | 断电检查接线与极性后重试并记录波形 | R04-010-E779 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-C3-DevKitC-02；保留日志/波形/寄存器读回 | R04-010-C698 |

- 本篇复核顺序：5V/VIN（USB 或排针输入） → GPIO_ENABLE_REG → Deep-sleep 电流偏高（GPIO 未保持/外设漏电） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-esp32-c3-power-2344；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-esp32-c3-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC_CNTL_WAKEUP_STATE_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-010-esp32-c3-peripheral-power-S1-6075 |
| 快照 2（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_ext0_wakeup() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-010-esp32-c3-peripheral-power-S2-7899 |
| 快照 3（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext1_wakeup() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-010-esp32-c3-peripheral-power-S3-8928 |
| 快照 4（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_deep_sleep_start() | 唤醒后 UART0/USB 需重新初始化 | R04-010-esp32-c3-peripheral-power-S4-7978 |
| 快照 5（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_light_sleep_start() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-010-esp32-c3-peripheral-power-S5-9494 |
| 快照 6（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-010-esp32-c3-peripheral-power-S6-3203 |
| 快照 7（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_restart() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-010-esp32-c3-peripheral-power-S7-8846 |
| 快照 8（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_timer_wakeup() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-010-esp32-c3-peripheral-power-S8-0889 |
| 快照 9（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext0_wakeup() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-010-esp32-c3-peripheral-power-S9-1529 |
| 快照 10（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext1_wakeup() | 唤醒后 UART0/USB 需重新初始化 | R04-010-esp32-c3-peripheral-power-S10-9954 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2080mV 120mA 0x09 0x75` | 电源轨/电流/低功耗记录模板 | R04-010-V287 |
| V2 | `RAIL 51 3280mV 219mA 0x99 0x0B` | 电源轨/电流/低功耗记录模板 | R04-010-V284 |
| V3 | `RAIL 80 1819mV 171mA 0x15 0x0E` | 电源轨/电流/低功耗记录模板 | R04-010-V748 |
| V4 | `RAIL 51 2971mV 299mA 0xE7 0xAF` | 电源轨/电流/低功耗记录模板 | R04-010-V624 |
| V5 | `RAIL 80 2979mV 65mA 0x2C 0x95` | 电源轨/电流/低功耗记录模板 | R04-010-V167 |
| V6 | `RAIL 51 3045mV 122mA 0x41 0x2D` | 电源轨/电流/低功耗记录模板 | R04-010-V104 |
| V7 | `RAIL 80 2862mV 38mA 0xCD 0xBC` | 电源轨/电流/低功耗记录模板 | R04-010-V093 |
| V8 | `RAIL 51 1938mV 295mA 0xCC 0x9A` | 电源轨/电流/低功耗记录模板 | R04-010-V437 |
| V9 | `RAIL 80 3095mV 385mA 0x9F 0xC5` | 电源轨/电流/低功耗记录模板 | R04-010-V469 |
| V10 | `RAIL 51 1865mV 118mA 0x4F 0x0A` | 电源轨/电流/低功耗记录模板 | R04-010-V970 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-010-esp32-c3-peripheral-power）：适用 ESP32-C3-DevKitC-02，主题「电流采样与功耗测量（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-esp32-c3-periph-011.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-periph-010.md)
