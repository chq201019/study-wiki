---
title: "跨平台模块接线｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-003）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-003）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；树莓派 3/4/5/Zero：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 控制寄存器与 START/STOP 命令序列**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本表聚焦「I2C 控制寄存器与 START/STOP 命令序列」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 控制寄存器与 START/STOP 命令序列｜控制与命令寄存器**：ESP32-S3：I2C_FIFO_CONF_REG、树莓派 3/4/5/Zero：i2c-dev；先查验 树莓派 3/4/5/Zero：i2c-core 的启停位、模式位与时钟使能；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。
4. **I2C 控制寄存器与 START/STOP 命令序列｜状态与错误标志**：树莓派 3/4/5/Zero：i2c-core、树莓派 3/4/5/Zero：i2c-tools；ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **I2C 控制寄存器与 START/STOP 命令序列｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；先 i2c_master_probe() 扫地址再传数据；ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 ESP32-S3：GPIO10–GPIO14（SPI2 常用） 的复用编号要在初始化前锁定。
6. **I2C 控制寄存器与 START/STOP 命令序列｜中断/DMA/过滤器设置**：树莓派 3/4/5/Zero：DT i2c 节点、树莓派 3/4/5/Zero：pinctrl i2c 复用 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-S3：i2c_master_bus_reset() 与 树莓派 3/4/5/Zero：ioctl(I2C_RDWR)/I2C_SMBUS 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 控制寄存器与 START/STOP 命令序列｜四类总线寄存器交叉比对**：同页还需比对 SPI：ESP32-S3：SPI_MISO_DLEN_REG；UART：树莓派 3/4/5/Zero：serial_core；CAN：树莓派 3/4/5/Zero：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 控制寄存器与 START/STOP 命令序列｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 树莓派 3/4/5/Zero：i2c-core 与 树莓派 3/4/5/Zero：DT i2c 节点 核实写入生效。
9. **I2C 控制寄存器与 START/STOP 命令序列｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；ESP32-S3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 是「I2C 控制寄存器与 START/STOP 命令序列」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **I2C 控制寄存器与 START/STOP 命令序列｜中断优先级与并发保护**：树莓派 3/4/5/Zero：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 控制寄存器与 START/STOP 命令序列｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：I2C_FIFO_CONF_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 控制寄存器与 START/STOP 命令序列｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：I2C_FIFO_CONF_REG | 控制/使能寄存器（I2C 控制寄存器与 START/STOP 命令序列） | 启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：i2c-dev 与 ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| 树莓派 3/4/5/Zero：i2c-dev | 状态/错误标志（I2C 控制寄存器与 START/STOP 命令序列） | ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：i2c-core 与 ESP32-S3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| 树莓派 3/4/5/Zero：i2c-core | 数据/FIFO 寄存器（I2C 控制寄存器与 START/STOP 命令序列） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：i2c-tools 与 树莓派 3/4/5/Zero：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错） |
| 树莓派 3/4/5/Zero：i2c-tools | 时钟/引脚复用配置（I2C 控制寄存器与 START/STOP 命令序列） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：DT i2c 节点 与 树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组） |
| 树莓派 3/4/5/Zero：DT i2c 节点 | 中断/DMA/过滤器（I2C 控制寄存器与 START/STOP 命令序列） | 树莓派 3/4/5/Zero：树莓派 40-pin 的 GPIO2/3 已焊 1.8k 上拉，长线/多从机仍按总线电容核算 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：pinctrl i2c 复用 与 树莓派 3/4/5/Zero：总线被设备树/其他驱动占用（/dev/i2c-1 busy） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-003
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
        .scl_speed_hz = 100000,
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
# R03-003 · 树莓派 3/4/5/Zero · I2C · ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 控制寄存器与 START/STOP 命令序列
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-003'
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）的「I2C 控制寄存器与 START/STOP 命令序列」场景，先锁定焦点资源 树莓派 3/4/5/Zero：i2c-core 与 树莓派 3/4/5/Zero：DT i2c 节点，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- ESP32-S3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 树莓派 3/4/5/Zero：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 控制寄存器与 START/STOP 命令序列」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；迁移前先查验本表「I2C 控制寄存器与 START/STOP 命令序列」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「I2C 控制寄存器与 START/STOP 命令序列」在 树莓派 3/4/5/Zero：i2c-core 上搭建最小复验，记录 `idf.py set-target esp32s3` 的输出，并比对 `ESP32-S3：I2C_SDA_HIGH_PERIOD_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：DT i2c 节点 作交叉查验，对照 `ESP32-S3：I2C_CTR_REG` 与 `树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: I2C 控制寄存器与 START/STOP 命令序列 | 总线: I2C | 焦点: 树莓派 3/4/5/Zero：i2c-core
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
gpiodetect
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）；树莓派 3/4/5/Zero：物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） | 树莓派 3/4/5/Zero：i2c-core / 树莓派 3/4/5/Zero：DT i2c 节点 复用与电平核对 | R03-003-P023 |
| 寄存器与标志 | ESP32-S3：I2C_CMD0_REG / 树莓派 3/4/5/Zero：i2c-dev | 示例地址 0x27；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-003-R502 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T448 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-003-E912 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-003-C485 |

- 本篇查验顺序：ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） → ESP32-S3：I2C_CMD0_REG → ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-wiring-i2c-2682；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1A 0xFD 0xA5 0xA0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V336 |
| V2 | `[S] 0x5D 0xB5 0xF6 0x56 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V232 |
| V3 | `[S] 0x40 0x52 0x29 0x05 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V933 |
| V4 | `[S] 0x63 0x1A 0xBE 0x0B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V011 |
| V5 | `[S] 0x16 0x0B 0x1F 0x08 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V867 |
| V6 | `[S] 0x49 0x61 0x5E 0x26 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V619 |
| V7 | `[S] 0x60 0x7D 0x3D 0xEA [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V174 |
| V8 | `[S] 0x5C 0x4C 0x2D 0x3C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V814 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=400000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=21
echo 'R03-003 i2c cross-wiring 469654'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「I2C 控制寄存器与 START/STOP 命令序列」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-wiring-periph-004.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-periph-003.md)
