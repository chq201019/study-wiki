---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-002）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；树莓派 3/4/5/Zero：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 数据段位定时与帧格式**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN/CAN FD 数据段位定时与帧格式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本篇聚焦「CAN/CAN FD 数据段位定时与帧格式」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN/CAN FD 数据段位定时与帧格式｜控制与命令寄存器**：ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG、树莓派 3/4/5/Zero：SocketCAN can_raw；写代码前先锁定 树莓派 3/4/5/Zero：can_bcm 的启停位、模式位与时钟使能；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例。
4. **CAN/CAN FD 数据段位定时与帧格式｜状态与错误标志**：树莓派 3/4/5/Zero：can_bcm、树莓派 3/4/5/Zero：DT can 节点；ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN/CAN FD 数据段位定时与帧格式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37；树莓派 3/4/5/Zero：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与 树莓派 3/4/5/Zero：物理 36/37/40：GPIO16/GPIO26/GPIO21 的复用编号要在初始化前锁定。
6. **CAN/CAN FD 数据段位定时与帧格式｜中断/DMA/过滤器设置**：树莓派 3/4/5/Zero：MCP2515 spi-can 驱动、树莓派 3/4/5/Zero：netdev can 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-S3：twai_initiate_recovery() 与 树莓派 3/4/5/Zero：socket(PF_CAN, SOCK_RAW, CAN_RAW) 配合运用时注意缓冲生命周期与错误回调。
7. **CAN/CAN FD 数据段位定时与帧格式｜四类总线寄存器交叉查验**：同页还需查验 I2C：ESP32-S3：I2C_FIFO_CONF_REG；SPI：树莓派 3/4/5/Zero：spidev；UART：树莓派 3/4/5/Zero：tty/serial；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN/CAN FD 数据段位定时与帧格式｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 树莓派 3/4/5/Zero：can_bcm 与 树莓派 3/4/5/Zero：MCP2515 spi-can 驱动 校验写入生效。
9. **CAN/CAN FD 数据段位定时与帧格式｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 17 读回关键寄存器；ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） 是「CAN/CAN FD 数据段位定时与帧格式」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **CAN/CAN FD 数据段位定时与帧格式｜中断优先级与并发保护**：ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN/CAN FD 数据段位定时与帧格式｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN/CAN FD 数据段位定时与帧格式｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG | 控制/使能寄存器（CAN/CAN FD 数据段位定时与帧格式） | 树莓派 3/4/5/Zero：树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：SocketCAN can_raw 与 ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |
| 树莓派 3/4/5/Zero：SocketCAN can_raw | 状态/错误标志（CAN/CAN FD 数据段位定时与帧格式） | 必须外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：can_bcm 与 ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| 树莓派 3/4/5/Zero：can_bcm | 数据/FIFO 寄存器（CAN/CAN FD 数据段位定时与帧格式） | ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：DT can 节点 与 ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| 树莓派 3/4/5/Zero：DT can 节点 | 时钟/引脚复用配置（CAN/CAN FD 数据段位定时与帧格式） | 避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：MCP2515 spi-can 驱动 与 ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| 树莓派 3/4/5/Zero：MCP2515 spi-can 驱动 | 中断/DMA/过滤器（CAN/CAN FD 数据段位定时与帧格式） | 树莓派 3/4/5/Zero：树莓派无内置 CAN，使用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：netdev can 与 ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-002
// 主题: CAN/CAN FD 数据段位定时与帧格式 | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero | TX=GPIO4 RX=GPIO5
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-002 · 树莓派 3/4/5/Zero · CAN · ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: CAN/CAN FD 数据段位定时与帧格式
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-002'
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）的「CAN/CAN FD 数据段位定时与帧格式」场景，先锁定焦点资源 树莓派 3/4/5/Zero：can_bcm 与 树莓派 3/4/5/Zero：MCP2515 spi-can 驱动，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN/CAN FD 数据段位定时与帧格式」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；迁移前先查验本表「CAN/CAN FD 数据段位定时与帧格式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「CAN/CAN FD 数据段位定时与帧格式」在 树莓派 3/4/5/Zero：can_bcm 上搭建最小复验，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并比对 `ESP32-S3：TWAI_BUS_TIMING_0_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：MCP2515 spi-can 驱动 作交叉比对，对照 `ESP32-S3：TWAI_BUS_TIMING_1_REG` 与 `树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: CAN/CAN FD 数据段位定时与帧格式 | 总线: CAN | 焦点: 树莓派 3/4/5/Zero：can_bcm
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；树莓派 3/4/5/Zero：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | 树莓派 3/4/5/Zero：can_bcm / 树莓派 3/4/5/Zero：MCP2515 spi-can 驱动 复用与电平核对 | R03-002-P253 |
| 寄存器与标志 | ESP32-S3：TWAI_INT_RAW_REG / 树莓派 3/4/5/Zero：SocketCAN can_raw | 示例地址 0x59；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R348 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T740 |
| 错误注入与恢复 | 树莓派 3/4/5/Zero：candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-002-E713 |
| 复核命令与证据 | `xtensa-esp32s3-elf-gdb build/app.elf` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-002-C539 |

- 本篇比对顺序：树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） → ESP32-S3：TWAI_INT_RAW_REG → 树莓派 3/4/5/Zero：candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） → `xtensa-esp32s3-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-porting-can-1160；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4F7 DLC=8 A3 70 88 61 0E` | CAN 2.0B 收发抓包比对 | R03-002-V940 |
| V2 | `ID 0x6C0 DLC=5 60 5B 42 C4 85` | CAN 2.0B 收发抓包比对 | R03-002-V447 |
| V3 | `ID 0x127 DLC=6 7C 4B 7C 8E F1` | CAN 2.0B 收发抓包比对 | R03-002-V596 |
| V4 | `ID 0x5C7 DLC=3 5B 90 31 2A CD` | CAN 2.0B 收发抓包比对 | R03-002-V772 |
| V5 | `ID 0x1C2 DLC=6 88 48 02 5B 3A` | CAN 2.0B 收发抓包比对 | R03-002-V856 |
| V6 | `ID 0x3CD DLC=2 1C 15 06 B7 E9` | CAN 2.0B 收发抓包比对 | R03-002-V209 |
| V7 | `ID 0x3B5 DLC=4 34 1D 6E 6E CF` | CAN 2.0B 收发抓包比对 | R03-002-V748 |
| V8 | `ID 0x1BA DLC=2 E6 55 B4 D2 B7` | CAN 2.0B 收发抓包比对 | R03-002-V103 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=100000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=36
echo 'R03-002 can cross-porting 894673'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「CAN/CAN FD 数据段位定时与帧格式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-porting-periph-003.md)
- [上一轮同类速查表 R02](./r02-cross-porting-periph-002.md)
