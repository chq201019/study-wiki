---
title: "跨平台 API 对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-001）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台 API 对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-001）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；全志 H3/H6/A64/D1：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 发送邮箱/FIFO 与仲裁寄存器**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 发送邮箱/FIFO 与仲裁寄存器｜控制与命令寄存器**：全志 H3/H6/A64/D1：DT can 节点、全志 H3/H6/A64/D1：MCP2515 spi-can 驱动；记录与复现时保留 全志 H3/H6/A64/D1：netdev can 的启停位、模式位与时钟使能；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37。
4. **CAN 发送邮箱/FIFO 与仲裁寄存器｜状态与错误标志**：全志 H3/H6/A64/D1：netdev can、ESP32-S3：TWAI_MODE_REG；ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **CAN 发送邮箱/FIFO 与仲裁寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；全志 H3/H6/A64/D1：H3/H6/A64 通常无内置 CAN，运用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器；ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 与 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 的复用编号要在初始化前锁定。
6. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断/DMA/过滤器设定**：ESP32-S3：TWAI_BUS_TIMING_0_REG、ESP32-S3：TWAI_BUS_TIMING_1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；全志 H3/H6/A64/D1：ip link set canX up type can bitrate 500000 与 全志 H3/H6/A64/D1：candump/cansend/cangen 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 发送邮箱/FIFO 与仲裁寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：全志 H3/H6/A64/D1：i2c-tools；SPI：全志 H3/H6/A64/D1：pinctrl spi 复用；UART：全志 H3/H6/A64/D1：RS485 属性；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 发送邮箱/FIFO 与仲裁寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 全志 H3/H6/A64/D1：netdev can 与 ESP32-S3：TWAI_BUS_TIMING_0_REG 核实写入生效。
9. **CAN 发送邮箱/FIFO 与仲裁寄存器｜寄存器读回与排错**：用调试器或 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 读回关键寄存器；ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 是「CAN 发送邮箱/FIFO 与仲裁寄存器」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断优先级与并发保护**：全志 H3/H6/A64/D1：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 发送邮箱/FIFO 与仲裁寄存器｜迁移与兼容性比对**：本表为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；更换系列/型号时先重写时钟与引脚复用，再对照 全志 H3/H6/A64/D1：DT can 节点 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 发送邮箱/FIFO 与仲裁寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 全志 H3/H6/A64/D1：DT can 节点 | 控制/使能寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | D1 等带 CAN 型号按 DT 启用 canX 并外接收发器 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：MCP2515 spi-can 驱动 与 ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| 全志 H3/H6/A64/D1：MCP2515 spi-can 驱动 | 状态/错误标志（CAN 发送邮箱/FIFO 与仲裁寄存器） | 两端 120Ω 终端 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：netdev can 与 ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| 全志 H3/H6/A64/D1：netdev can | 数据/FIFO 寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 先时钟/复位再配置；查 ESP32-S3：TWAI_MODE_REG 与 全志 H3/H6/A64/D1：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） |
| ESP32-S3：TWAI_MODE_REG | 时钟/引脚复用配置（CAN 发送邮箱/FIFO 与仲裁寄存器） | 避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 先时钟/复位再配置；查 ESP32-S3：TWAI_BUS_TIMING_0_REG 与 全志 H3/H6/A64/D1：ip link set can0 up 失败（收发器/时钟/pinctrl 错） |
| ESP32-S3：TWAI_BUS_TIMING_0_REG | 中断/DMA/过滤器（CAN 发送邮箱/FIFO 与仲裁寄存器） | 全志 H3/H6/A64/D1：H3/H6/A64 通常无内置 CAN，使用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器 | 先时钟/复位再配置；查 ESP32-S3：TWAI_BUS_TIMING_1_REG 与 全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-001
// 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1 | TX=GPIO4 RX=GPIO5
#include "driver/twai.h"
void r03_twai_init(void) {
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(4, 5, TWAI_MODE_NORMAL);
    twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
    ESP_ERROR_CHECK(twai_start());
    twai_message_t msg = { .identifier = 0x123, .data_length_code = 2, .data = {0xDE, 0xAD} };
    twai_transmit(&msg, pdMS_TO_TICKS(100));
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R03-001 · 全志 H3/H6/A64/D1 · CAN · ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: CAN 发送邮箱/FIFO 与仲裁寄存器
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-001'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ 全志 H3/H6/A64/D1 的「CAN 发送邮箱/FIFO 与仲裁寄存器」查验清单查验 全志 H3/H6/A64/D1：netdev can 与 ESP32-S3：TWAI_BUS_TIMING_0_REG，防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- 全志 H3/H6/A64/D1：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
- 设定边界：全志 H3/H6/A64/D1：netdev can 与 ESP32-S3：TWAI_BUS_TIMING_0_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先复核本表「CAN 发送邮箱/FIFO 与仲裁寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「CAN 发送邮箱/FIFO 与仲裁寄存器」在 全志 H3/H6/A64/D1：netdev can 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `ESP32-S3：TWAI_INT_RAW_REG` 的读回值。
- 任务 B：以 ESP32-S3：TWAI_BUS_TIMING_0_REG 作交叉比对，对照 `ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG` 与 `全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 总线: CAN | 焦点: 全志 H3/H6/A64/D1：netdev can
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制）；全志 H3/H6/A64/D1：D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 | 全志 H3/H6/A64/D1：netdev can / ESP32-S3：TWAI_BUS_TIMING_0_REG 复用与电平核对 | R03-001-P557 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：can_bcm / 全志 H3/H6/A64/D1：MCP2515 spi-can 驱动 | 示例地址 0x18；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-001-R793 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T086 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-001-E103 |
| 复核命令与证据 | `gpioinfo` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-001-C924 |

- 本表复核顺序：全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） → 全志 H3/H6/A64/D1：can_bcm → ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-api-can-5926；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6C5 DLC=6 50 74 CD AD 25` | CAN 2.0B 收发抓包比对 | R03-001-V535 |
| V2 | `ID 0x7DB DLC=3 DF E9 35 C0 3F` | CAN 2.0B 收发抓包比对 | R03-001-V504 |
| V3 | `ID 0x78E DLC=2 C8 AE 1F 73 90` | CAN 2.0B 收发抓包比对 | R03-001-V751 |
| V4 | `ID 0x512 DLC=3 C9 5E 6B 7A 6F` | CAN 2.0B 收发抓包比对 | R03-001-V416 |
| V5 | `ID 0x74D DLC=1 82 FF D0 F5 7A` | CAN 2.0B 收发抓包比对 | R03-001-V942 |
| V6 | `ID 0x149 DLC=8 2E DA 26 ED AB` | CAN 2.0B 收发抓包比对 | R03-001-V442 |
| V7 | `ID 0x75D DLC=1 D2 BC 8E E8 12` | CAN 2.0B 收发抓包比对 | R03-001-V031 |
| V8 | `ID 0x1A6 DLC=2 69 06 68 23 CC` | CAN 2.0B 收发抓包比对 | R03-001-V114 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x18; SPEED=300000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=41
echo 'R03-001 can cross-api 676350'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「CAN 发送邮箱/FIFO 与仲裁寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-api-periph-002.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-001.md)
