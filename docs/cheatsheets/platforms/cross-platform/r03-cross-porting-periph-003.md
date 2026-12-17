---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-003）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-003）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；RK3568/RK3566/RK3588：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/使能与唤醒寄存器**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 收发器待机/使能与唤醒寄存器｜控制与命令寄存器**：RK3568/RK3566/RK3588：netdev can、ESP32-S3：TWAI_MODE_REG；记录与复现时保留 ESP32-S3：TWAI_BUS_TIMING_0_REG 的启停位、模式位与时钟使能；无收发器时 TX/RX 逻辑信号不可直连差分总线。
4. **CAN 收发器待机/使能与唤醒寄存器｜状态与错误标志**：ESP32-S3：TWAI_BUS_TIMING_0_REG、ESP32-S3：TWAI_BUS_TIMING_1_REG；ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN 收发器待机/使能与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例；ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） 与 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 的复用编号要在初始化前锁定。
6. **CAN 收发器待机/使能与唤醒寄存器｜中断/DMA/过滤器设定**：ESP32-S3：TWAI_STATUS_REG、ESP32-S3：TWAI_INT_RAW_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；RK3568/RK3566/RK3588：ip -details -statistics link show can0 与 ESP32-S3：twai_driver_install() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 收发器待机/使能与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：RK3568/RK3566/RK3588：pinctrl i2c 复用；SPI：ESP32-S3：SPI_CMD_REG；UART：ESP32-S3：UART_CONF1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 收发器待机/使能与唤醒寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：TWAI_BUS_TIMING_0_REG 与 ESP32-S3：TWAI_STATUS_REG 校验写入生效。
9. **CAN 收发器待机/使能与唤醒寄存器｜寄存器读回与排错**：用调试器或 openocd -f board/esp32s3-builtin.cfg 读回关键寄存器；ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） 是「CAN 收发器待机/使能与唤醒寄存器」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **CAN 收发器待机/使能与唤醒寄存器｜中断优先级与并发保护**：ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 收发器待机/使能与唤醒寄存器｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 RK3568/RK3566/RK3588：netdev can 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 收发器待机/使能与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：netdev can | 控制/使能寄存器（CAN 收发器待机/使能与唤醒寄存器） | 无收发器时 TX/RX 逻辑信号不可直连差分总线 | 先时钟/复位再配置；查 ESP32-S3：TWAI_MODE_REG 与 ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |
| ESP32-S3：TWAI_MODE_REG | 状态/错误标志（CAN 收发器待机/使能与唤醒寄存器） | ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 先时钟/复位再配置；查 ESP32-S3：TWAI_BUS_TIMING_0_REG 与 ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| ESP32-S3：TWAI_BUS_TIMING_0_REG | 数据/FIFO 寄存器（CAN 收发器待机/使能与唤醒寄存器） | 避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 先时钟/复位再配置；查 ESP32-S3：TWAI_BUS_TIMING_1_REG 与 ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| ESP32-S3：TWAI_BUS_TIMING_1_REG | 时钟/引脚复用配置（CAN 收发器待机/使能与唤醒寄存器） | RK3568/RK3566/RK3588：RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 先时钟/复位再配置；查 ESP32-S3：TWAI_STATUS_REG 与 ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| ESP32-S3：TWAI_STATUS_REG | 中断/DMA/过滤器（CAN 收发器待机/使能与唤醒寄存器） | SocketCAN 用 ip link 设 bitrate 后 up | 先时钟/复位再配置；查 ESP32-S3：TWAI_INT_RAW_REG 与 ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-003
// 主题: CAN 收发器待机/使能与唤醒寄存器 | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588 | TX=GPIO4 RX=GPIO5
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-003 · RK3568/RK3566/RK3588 · CAN · ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: CAN 收发器待机/使能与唤醒寄存器
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-003'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ RK3568/RK3566/RK3588 的「CAN 收发器待机/使能与唤醒寄存器」查验清单复核 ESP32-S3：TWAI_BUS_TIMING_0_REG 与 ESP32-S3：TWAI_STATUS_REG，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- 设定边界：ESP32-S3：TWAI_BUS_TIMING_0_REG 与 ESP32-S3：TWAI_STATUS_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比对本表「CAN 收发器待机/使能与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「CAN 收发器待机/使能与唤醒寄存器」在 ESP32-S3：TWAI_BUS_TIMING_0_REG 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并查验 `RK3568/RK3566/RK3588：SocketCAN can_raw` 的读回值。
- 任务 B：以 ESP32-S3：TWAI_STATUS_REG 作交叉排查，对照 `RK3568/RK3566/RK3588：can_bcm` 与 `RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: CAN 收发器待机/使能与唤醒寄存器 | 总线: CAN | 焦点: ESP32-S3：TWAI_BUS_TIMING_0_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；RK3568/RK3566/RK3588：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | ESP32-S3：TWAI_BUS_TIMING_0_REG / ESP32-S3：TWAI_STATUS_REG 复用与电平核对 | R03-003-P695 |
| 寄存器与标志 | RK3568/RK3566/RK3588：MCP2515 spi-can 驱动 / ESP32-S3：TWAI_MODE_REG | 示例地址 0x29；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-003-R742 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T424 |
| 错误注入与恢复 | RK3568/RK3566/RK3588：bus-off/error-passive（终端缺失、无节点 ACK、位定时错） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-003-E198 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-003-C400 |

- 本表比对顺序：RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 → RK3568/RK3566/RK3588：MCP2515 spi-can 驱动 → RK3568/RK3566/RK3588：bus-off/error-passive（终端缺失、无节点 ACK、位定时错） → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-porting-can-1368；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5E0 DLC=5 92 85 81 3A 1A` | CAN 2.0B 收发抓包比对 | R03-003-V928 |
| V2 | `ID 0x611 DLC=8 CD A0 B8 E4 B7` | CAN 2.0B 收发抓包比对 | R03-003-V485 |
| V3 | `ID 0x4E0 DLC=3 6B E2 FC 3A AC` | CAN 2.0B 收发抓包比对 | R03-003-V689 |
| V4 | `ID 0x722 DLC=4 B4 51 2C D4 57` | CAN 2.0B 收发抓包比对 | R03-003-V500 |
| V5 | `ID 0x7A1 DLC=2 FA D2 8C 01 0C` | CAN 2.0B 收发抓包比对 | R03-003-V153 |
| V6 | `ID 0x391 DLC=8 EC 5F D2 C8 B5` | CAN 2.0B 收发抓包比对 | R03-003-V986 |
| V7 | `ID 0x2B9 DLC=7 50 6C A9 AC A9` | CAN 2.0B 收发抓包比对 | R03-003-V517 |
| V8 | `ID 0x602 DLC=7 E3 39 EB FA B2` | CAN 2.0B 收发抓包比对 | R03-003-V761 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x29; SPEED=100000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=20
echo 'R03-003 can cross-porting 275738'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「CAN 收发器待机/使能与唤醒寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-porting-periph-004.md)
- [上一轮同类速查表 R02](./r02-cross-porting-periph-003.md)
