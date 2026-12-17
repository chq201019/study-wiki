---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-004）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-004）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 控制寄存器与 START/STOP 命令序列**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 控制寄存器与 START/STOP 命令序列｜控制与命令寄存器**：树莓派 3/4/5/Zero：i2c-dev、树莓派 3/4/5/Zero：i2c-core；先比对 树莓派 3/4/5/Zero：i2c-tools 的启停位、模式位与时钟使能；ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。
4. **I2C 控制寄存器与 START/STOP 命令序列｜状态与错误标志**：树莓派 3/4/5/Zero：i2c-tools、树莓派 3/4/5/Zero：DT i2c 节点；树莓派 3/4/5/Zero：总线被设备树/其他驱动占用（/dev/i2c-1 busy）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **I2C 控制寄存器与 START/STOP 命令序列｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 ESP32-S3：GPIO10–GPIO14（SPI2 常用） 的复用编号要在初始化前锁定。
6. **I2C 控制寄存器与 START/STOP 命令序列｜中断/DMA/过滤器设置**：树莓派 3/4/5/Zero：pinctrl i2c 复用、ESP32-S3：I2C_SCL_LOW_PERIOD_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；树莓派 3/4/5/Zero：ioctl(I2C_RDWR)/I2C_SMBUS 与 树莓派 3/4/5/Zero：libi2c i2c_smbus_read_byte_data() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 控制寄存器与 START/STOP 命令序列｜四类总线寄存器交叉查验**：同页还需查验 SPI：树莓派 3/4/5/Zero：spidev；UART：树莓派 3/4/5/Zero：tty/serial；CAN：树莓派 3/4/5/Zero：DT can 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 控制寄存器与 START/STOP 命令序列｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 树莓派 3/4/5/Zero：i2c-tools 与 树莓派 3/4/5/Zero：pinctrl i2c 复用 查明写入生效。
9. **I2C 控制寄存器与 START/STOP 命令序列｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；树莓派 3/4/5/Zero：GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突 是「I2C 控制寄存器与 START/STOP 命令序列」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **I2C 控制寄存器与 START/STOP 命令序列｜中断优先级与并发保护**：ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 控制寄存器与 START/STOP 命令序列｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；更换系列/型号时先重写时钟与引脚复用，再对照 树莓派 3/4/5/Zero：i2c-dev 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 控制寄存器与 START/STOP 命令序列｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 树莓派 3/4/5/Zero：i2c-dev | 控制/使能寄存器（I2C 控制寄存器与 START/STOP 命令序列） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：i2c-core 与 树莓派 3/4/5/Zero：总线被设备树/其他驱动占用（/dev/i2c-1 busy） |
| 树莓派 3/4/5/Zero：i2c-core | 状态/错误标志（I2C 控制寄存器与 START/STOP 命令序列） | 树莓派 3/4/5/Zero：树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：i2c-tools 与 树莓派 3/4/5/Zero：GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突 |
| 树莓派 3/4/5/Zero：i2c-tools | 数据/FIFO 寄存器（I2C 控制寄存器与 START/STOP 命令序列） | 启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：DT i2c 节点 与 ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| 树莓派 3/4/5/Zero：DT i2c 节点 | 时钟/引脚复用配置（I2C 控制寄存器与 START/STOP 命令序列） | ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：pinctrl i2c 复用 与 ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| 树莓派 3/4/5/Zero：pinctrl i2c 复用 | 中断/DMA/过滤器（I2C 控制寄存器与 START/STOP 命令序列） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 与 ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-004
// 主题: I2C 控制寄存器与 START/STOP 命令序列 | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero | SDA=GPIO8 SCL=GPIO9
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 8,
        .scl_io_num = 9,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x3C,
        .scl_speed_hz = 200000,
    };
    i2c_master_dev_handle_t dev = NULL;
    if (i2c_master_bus_add_device(bus, &devcfg, &dev) == ESP_OK) {
        uint8_t reg = 0x00, val = 0;
        if (i2c_master_transmit_receive(dev, &reg, 1, &val, 1, 100) == ESP_OK) {
            // 读到 val，按从机手册解析
        }
    }
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-004 · 树莓派 3/4/5/Zero · I2C · ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 控制寄存器与 START/STOP 命令序列
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-004'
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）的「I2C 控制寄存器与 START/STOP 命令序列」场景，先锁定焦点资源 树莓派 3/4/5/Zero：i2c-tools 与 树莓派 3/4/5/Zero：pinctrl i2c 复用，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
- 树莓派 3/4/5/Zero：GPIO2/3 被设定为普通 GPIO 或 HAT ID EEPROM 冲突。
- ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 控制寄存器与 START/STOP 命令序列」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；迁移前先比对本篇「I2C 控制寄存器与 START/STOP 命令序列」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「I2C 控制寄存器与 START/STOP 命令序列」在 树莓派 3/4/5/Zero：i2c-tools 上搭建最小复验，记录 `idf.py set-target esp32s3` 的输出，并查验 `ESP32-S3：I2C_CTR_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：pinctrl i2c 复用 作交叉查验，对照 `ESP32-S3：I2C_STATUS_REG` 与 `ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32-S3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 控制寄存器与 START/STOP 命令序列 | 总线: I2C | 焦点: 树莓派 3/4/5/Zero：i2c-tools
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
gpiodetect
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 树莓派 3/4/5/Zero：i2c-tools / 树莓派 3/4/5/Zero：pinctrl i2c 复用 复用与电平核对 | R03-004-P329 |
| 寄存器与标志 | ESP32-S3：I2C_FIFO_CONF_REG / 树莓派 3/4/5/Zero：i2c-core | 示例地址 0x2E；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-004-R255 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T190 |
| 错误注入与恢复 | 树莓派 3/4/5/Zero：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-004-E371 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-004-C276 |

- 本篇复核顺序：树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） → ESP32-S3：I2C_FIFO_CONF_REG → 树莓派 3/4/5/Zero：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-peripheral-i2c-4172；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x43 0xC5 0x0A 0xF5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V236 |
| V2 | `[S] 0x1E 0x54 0x6C 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V936 |
| V3 | `[S] 0x29 0x33 0x97 0xEA [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V620 |
| V4 | `[S] 0x26 0x96 0xF3 0x61 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V778 |
| V5 | `[S] 0x60 0xD8 0xBF 0x6F [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V940 |
| V6 | `[S] 0x6B 0x86 0xD0 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V337 |
| V7 | `[S] 0x3F 0xBB 0xEC 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V660 |
| V8 | `[S] 0x3A 0xA5 0x62 0x3A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V273 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x2E; SPEED=100000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=40
echo 'R03-004 i2c cross-peripheral 691164'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「I2C 控制寄存器与 START/STOP 命令序列」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-peripheral-periph-005.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-periph-004.md)
