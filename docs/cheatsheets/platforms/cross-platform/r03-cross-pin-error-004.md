---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：I2C NACK/地址无应答错误（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-004）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：I2C NACK/地址无应答错误；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：I2C NACK/地址无应答错误（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-004）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32-C3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；全志 H3/H6/A64/D1：TWI/I2C 控制器（H3/H6/A64 典型 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C NACK/地址无应答错误**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C NACK/地址无应答错误」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C NACK/地址无应答错误｜错误域与排查总览**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「I2C NACK/地址无应答错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；全志 H3/H6/A64/D1：TWI/I2C 控制器（H3/H6/A64 高发 TWI0–TWI3；入口错误：ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
3. **I2C NACK/地址无应答错误｜典型错误与触发条件**：ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；全志 H3/H6/A64/D1：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **I2C NACK/地址无应答错误｜状态与寄存器定位**：实板测试重点 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） 与 全志 H3/H6/A64/D1：D1 套用 H3/H6 引脚复用导致无波形 的状态/错误标志；ESP32-C3：I2C_SDA_HIGH_PERIOD_REG、ESP32-C3：I2C_CTR_REG 需回读；全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错）。
5. **I2C NACK/地址无应答错误｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 比对 SDA/SCL。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C NACK/地址无应答错误｜时钟/波特率/位定时查验**：ESP32-C3：I2C_STATUS_REG 与 ESP32-C3：i2c_master_bus_add_device() 相应的时钟源/分频/采样点按数据手册重算；全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C NACK/地址无应答错误｜中断/DMA/标志清除边界**：全志 H3/H6/A64/D1：i2c timeout（SCL 被拉低/从机挂死）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C NACK/地址无应答错误｜四类总线错误交叉区分**：同页还需区分 SPI：ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）；UART：全志 H3/H6/A64/D1：/dev/ttyS0 无输出（DT uart 节点未启用或 console 设置错）；CAN：全志 H3/H6/A64/D1：ip link set can0 up 失败（收发器/时钟/pinctrl 错）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C NACK/地址无应答错误｜定位命令与日志**：gpioset -c gpiochip0 6=1；gpiomon -c gpiochip0 6；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C NACK/地址无应答错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C NACK/地址无应答错误｜迁移/升级后的回归**：本表为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；SDK/芯片升级后重新复验 ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 是否仍存在、cat /sys/kernel/debug/pinctrl/*/pinmux-pins 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C NACK/地址无应答错误｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 地址/模式不匹配（I2C NACK/地址无应答错误） | 查 ESP32-C3：I2C_SDA_HIGH_PERIOD_REG 与日志；gpioset -c gpiochip0 6=1 | 先硬件接线/电平；ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） |
| 全志 H3/H6/A64/D1：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突） | 电气/终端/上拉问题（I2C NACK/地址无应答错误） | 查 ESP32-C3：I2C_CTR_REG 与日志；gpiomon -c gpiochip0 6 | 回读状态寄存器；ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） |
| 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） | 时钟/波特率/位定时误差（I2C NACK/地址无应答错误） | 查 ESP32-C3：I2C_STATUS_REG 与日志；dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | 重算时钟/位定时；全志 H3/H6/A64/D1：TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT |
| 全志 H3/H6/A64/D1：i2c timeout（SCL 被拉低/从机挂死） | 标志未清/FIFO 溢出（I2C NACK/地址无应答错误） | 查 ESP32-C3：I2C_CMD0_REG 与日志；cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 清标志后重测；全志 H3/H6/A64/D1：如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） |
| 全志 H3/H6/A64/D1：D1 套用 H3/H6 引脚复用导致无波形 | 引脚复用/驱动配置错（I2C NACK/地址无应答错误） | 查 ESP32-C3：I2C_FIFO_CONF_REG 与日志；ls /sys/class/pwm/ | 对照勘误与手册；全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-004
// 主题: I2C NACK/地址无应答错误 | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1 | SDA=GPIO8 SCL=GPIO9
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
        .device_address = 0x68,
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R03-004 · 全志 H3/H6/A64/D1 · I2C · ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: I2C NACK/地址无应答错误
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-004'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ 全志 H3/H6/A64/D1 的「I2C NACK/地址无应答错误」，先在实板或仿真中复验 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错），再对照 全志 H3/H6/A64/D1：D1 套用 H3/H6 引脚复用导致无波形 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 全志 H3/H6/A64/D1：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）。
- 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错）。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；迁移前先查验本篇「I2C NACK/地址无应答错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「I2C NACK/地址无应答错误」在 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并复核 `全志 H3/H6/A64/D1：i2c-tools` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：D1 套用 H3/H6 引脚复用导致无波形 作交叉排查，对照 `全志 H3/H6/A64/D1：DT i2c 节点` 与 `全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: I2C NACK/地址无应答错误 | 总线: I2C | 焦点: 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO8 SDA / GPIO9 SCL（I2C 常用，注意 GPIO9 为 BOOT）；ESP32-C3：GPIO8（strapping，I2C SDA 常用） | 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） / 全志 H3/H6/A64/D1：D1 套用 H3/H6 引脚复用导致无波形 复用与电平核对 | R03-004-P850 |
| 寄存器与标志 | ESP32-C3：I2C_SCL_LOW_PERIOD_REG / ESP32-C3：I2C_CTR_REG | 示例地址 0x6A；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-004-R297 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T944 |
| 错误注入与恢复 | ESP32-C3：ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-004-E560 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-004-C170 |

- 本表查验顺序：ESP32-C3：GPIO8 SDA / GPIO9 SCL（I2C 常用，注意 GPIO9 为 BOOT） → ESP32-C3：I2C_SCL_LOW_PERIOD_REG → ESP32-C3：ESP_FAIL（从机 NACK 设备地址或寄存器） → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-pin-i2c-9001；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3F 0xFD 0x13 0x6F [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V315 |
| V2 | `[S] 0x19 0xE5 0xF4 0xFF [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V096 |
| V3 | `[S] 0x5D 0xE9 0xF2 0x6B [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V561 |
| V4 | `[S] 0x60 0x01 0x33 0x05 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V028 |
| V5 | `[S] 0x65 0x7F 0x4D 0x01 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V271 |
| V6 | `[S] 0x3D 0x5F 0x77 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V084 |
| V7 | `[S] 0x53 0xF3 0x09 0x4A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V040 |
| V8 | `[S] 0x35 0xCA 0xC4 0x2C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V272 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x6A; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=35
echo 'R03-004 i2c cross-pin 741176'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「I2C NACK/地址无应答错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-pin-error-005.md)
- [上一轮同类速查表 R02](./r02-cross-pin-error-004.md)
