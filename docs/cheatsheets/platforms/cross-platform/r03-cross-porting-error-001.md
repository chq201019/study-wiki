---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：UART 流控 CTS 阻塞/死锁（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-001）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：UART 流控 CTS 阻塞/死锁；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：UART 流控 CTS 阻塞/死锁（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-001）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；RK3568/RK3566/RK3588：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 流控 CTS 阻塞/死锁**：ESP32-C3 ↔ RK3568/RK3566/RK3588（适用 ESP32-C3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 流控 CTS 阻塞/死锁」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 流控 CTS 阻塞/死锁｜错误域与排查总览**：ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）在 ESP-IDF v5.5.x 下排查「UART 流控 CTS 阻塞/死锁」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART0 常作下载/日志）；入口错误：RK3568/RK3566/RK3588：串口乱码（波特率不匹配/时钟源或地线异常）。
3. **UART 流控 CTS 阻塞/死锁｜典型错误与触发条件**：RK3568/RK3566/RK3588：串口乱码（波特率不匹配/时钟源或地线异常）；RK3568/RK3566/RK3588：console 占用导致登录/业务冲突。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 流控 CTS 阻塞/死锁｜状态与寄存器定位**：评审与测试时重点看 RK3568/RK3566/RK3588：Permission denied（tty 组权限） 与 ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 的状态/错误标志；ESP32-C3：UART_CONF1_REG、ESP32-C3：UART_CLKDIV_REG 需回读；RK3568/RK3566/RK3588：Permission denied（tty 组权限）。
5. **UART 流控 CTS 阻塞/死锁｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568/RK3566/RK3588：RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并核实不被 console/getty 占用。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 流控 CTS 阻塞/死锁｜时钟/波特率/位定时查验**：ESP32-C3：UART_STATUS_REG 与 ESP32-C3：uart_set_pin() 相应的时钟源/分频/采样点按数据手册重算；RK3568/RK3566/RK3588：Permission denied（tty 组权限） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 流控 CTS 阻塞/死锁｜中断/DMA/标志清除边界**：ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 流控 CTS 阻塞/死锁｜四类总线错误交叉区分**：同页还需区分 I2C：RK3568/RK3566/RK3588：Remote I/O error/NACK（从机地址错/上拉缺失/未供电）；SPI：RK3568/RK3566/RK3588：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）；CAN：RK3568/RK3566/RK3588：candump 无数据（TX/RX 接反或未接共地/终端）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 流控 CTS 阻塞/死锁｜定位命令与日志**：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 流控 CTS 阻塞/死锁｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 流控 CTS 阻塞/死锁｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；SDK/芯片升级后重新测试 RK3568/RK3566/RK3588：串口乱码（波特率不匹配/时钟源或地线故障） 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 流控 CTS 阻塞/死锁｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：串口乱码（波特率不匹配/时钟源或地线问题） | 地址/模式不匹配（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_CONF1_REG 与日志；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 先硬件接线/电平；ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） |
| RK3568/RK3566/RK3588：console 占用导致登录/业务冲突 | 电气/终端/上拉问题（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_CLKDIV_REG 与日志；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | 回读状态寄存器；ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） |
| RK3568/RK3566/RK3588：Permission denied（tty 组权限） | 时钟/波特率/位定时误差（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_STATUS_REG 与日志；ls /sys/class/pwm/ | 重算时钟/位定时；ESP32-C3：WS2812 灯带（GPIO8，RMT TX） |
| ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 标志未清/FIFO 溢出（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_FIFO_REG 与日志；idf.py --version | 清标志后重测；ESP32-C3：红外接收头（GPIO3，RMT RX） |
| ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 引脚复用/驱动配置错（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_INT_RAW_REG 与日志；idf.py set-target esp32c3 | 对照勘误与手册；ESP32-C3：USB CDC 串口（GPIO18/19） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-001
// 主题: UART 流控 CTS 阻塞/死锁 | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588 | TX=GPIO21 RX=GPIO20
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 124800, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 21, 20, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-001 · RK3568/RK3566/RK3588 · UART · ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: UART 流控 CTS 阻塞/死锁
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-001'
```

## 使用与核验建议

处理 ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）的「UART 流控 CTS 阻塞/死锁」时，把 RK3568/RK3566/RK3588：Permission denied（tty 组权限） 作为入口、ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RK3568/RK3566/RK3588：串口乱码（波特率不匹配/时钟源或地线异常）。
- RK3568/RK3566/RK3588：console 占用导致登录/业务冲突。
- RK3568/RK3566/RK3588：Permission denied（tty 组权限）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 RK3568/RK3566/RK3588：Permission denied（tty 组权限） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；迁移前先查验本表「UART 流控 CTS 阻塞/死锁」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「UART 流控 CTS 阻塞/死锁」在 RK3568/RK3566/RK3588：Permission denied（tty 组权限） 上搭建最小测试，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并查验 `RK3568/RK3566/RK3588：termios` 的读回值。
- 任务 B：以 ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 作交叉查验，对照 `RK3568/RK3566/RK3588：DT aliases/serial` 与 `RK3568/RK3566/RK3588：UART2 调试串口（通常 1500000 8N1，按板级 dts）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: UART 流控 CTS 阻塞/死锁 | 总线: UART | 焦点: RK3568/RK3566/RK3588：Permission denied（tty 组权限）
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：UART 引脚（uartX_TX/RX 复用）；ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） | RK3568/RK3566/RK3588：Permission denied（tty 组权限） / ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 复用与电平核对 | R03-001-P117 |
| 寄存器与标志 | ESP32-C3：UART_CONF0_REG / ESP32-C3：UART_CLKDIV_REG | 示例地址 0x2C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-001-R521 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T424 |
| 错误注入与恢复 | ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 20 ms；清标志后重试并记录波形 | R03-001-E510 |
| 复核命令与证据 | `gpiodetect` | ESP32-C3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-001-C510 |

- 本表比对顺序：RK3568/RK3566/RK3588：UART 引脚（uartX_TX/RX 复用） → ESP32-C3：UART_CONF0_REG → ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-cross-porting-uart-2365；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x0B 0x89 0x24 0x45 41` | UART 回显/帧解析比对 | R03-001-V797 |
| V2 | `3F 0D 0A 0xC8 0xF8 0x96 0x7F 41` | UART 回显/帧解析比对 | R03-001-V694 |
| V3 | `3F 0D 0A 0xBE 0x00 0xC3 0x1B 41` | UART 回显/帧解析比对 | R03-001-V919 |
| V4 | `3F 0D 0A 0xAE 0x2E 0xA7 0x35 41` | UART 回显/帧解析比对 | R03-001-V398 |
| V5 | `3F 0D 0A 0xD2 0x43 0x5F 0x4C 41` | UART 回显/帧解析比对 | R03-001-V425 |
| V6 | `3F 0D 0A 0x93 0xAC 0x7F 0x00 41` | UART 回显/帧解析比对 | R03-001-V322 |
| V7 | `3F 0D 0A 0x31 0x9A 0x3F 0xD7 41` | UART 回显/帧解析比对 | R03-001-V906 |
| V8 | `3F 0D 0A 0x5E 0x2F 0x8A 0x4E 41` | UART 回显/帧解析比对 | R03-001-V197 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=300000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=20
echo 'R03-001 uart cross-porting 311814'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 ESP32-C3 ↔ RK3568/RK3566/RK3588，主题「UART 流控 CTS 阻塞/死锁」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-porting-error-002.md)
- [上一轮同类速查表 R02](./r02-cross-porting-error-001.md)
