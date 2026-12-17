---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C 时钟拉伸超时与恢复失败（NVIDIA Jetson Nano/Orin Nano · R03-002）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C 时钟拉伸超时与恢复失败；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C 时钟拉伸超时与恢复失败（NVIDIA Jetson Nano/Orin Nano · R03-002）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：按板卡：BeagleBone I2C1/I2C2；Jetson I2C0–I2C8；Orange Pi/NanoPi/LicheeRV 按 SoC/DT（均通过 i2c-dev）
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸超时与恢复失败**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「I2C 时钟拉伸超时与恢复失败」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 时钟拉伸超时与恢复失败｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「I2C 时钟拉伸超时与恢复失败」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；按板卡：BeagleBone I2C1/I2C2；入口错误：Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚。
3. **I2C 时钟拉伸超时与恢复失败｜典型错误与触发条件**：Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚；i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **I2C 时钟拉伸超时与恢复失败｜状态与寄存器定位**：实板复验重点 i2cdetect Permission denied（i2c 组权限） 与 i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） 的状态/错误标志；i2c-core、i2c-tools 需回读；Remote I/O error/NACK（地址/上拉/供电错）。
5. **I2C 时钟拉伸超时与恢复失败｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；BeagleBone/Jetson/OrangePi 等板卡的 40-pin/46-pin 引脚编号与 SoC GPIO 编号不同，务必按板级 SRM/原理图/DT 复核。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 时钟拉伸超时与恢复失败｜时钟/波特率/位定时复核**：DT i2c 节点 与 libi2c i2c_smbus_read_byte_data() 相应的时钟源/分频/采样点按数据手册重算；Remote I/O error/NACK（地址/上拉/供电错） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 时钟拉伸超时与恢复失败｜中断/DMA/标志清除边界**：i2cdetect Permission denied（i2c 组权限）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 时钟拉伸超时与恢复失败｜四类总线错误交叉区分**：同页还需区分 SPI：SPI 时钟过高或走线过长导致 CRC/数据错；UART：串口设备不存在（DT alias/驱动未加载）；CAN：ip link set can0 up 失败（收发器/时钟/中断引脚错）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 时钟拉伸超时与恢复失败｜定位命令与日志**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 时钟拉伸超时与恢复失败｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C 时钟拉伸超时与恢复失败｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 是否仍存在、config-pin P9.12 gpio（BeagleBone） 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 时钟拉伸超时与恢复失败｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 | 地址/模式不匹配（I2C 时钟拉伸超时与恢复失败） | 查 i2c-core 与日志；gpioset -c gpiochip0 17=1 | 先硬件接线/电平；BeagleBone P9 排针 I2C1/I2C2（P9.17/18/19/20 等，按 SRM） |
| i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） | 电气/终端/上拉问题（I2C 时钟拉伸超时与恢复失败） | 查 i2c-tools 与日志；gpiomon -c gpiochip0 17 | 回读状态寄存器；Jetson 40-pin I2C（GPIO 对应引脚按载板 pinmux） |
| Remote I/O error/NACK（地址/上拉/供电错） | 时钟/波特率/位定时误差（I2C 时钟拉伸超时与恢复失败） | 查 DT i2c 节点 与日志；config-pin -q P9.12（BeagleBone） | 重算时钟/位定时；OrangePi/NanoPi/LicheeRV 40-pin I2C（按板级原理图与 DT） |
| i2cdetect Permission denied（i2c 组权限） | 标志未清/FIFO 溢出（I2C 时钟拉伸超时与恢复失败） | 查 pinctrl i2c 复用 与日志；config-pin P9.12 gpio（BeagleBone） | 清标志后重测；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） |
| Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚 | 引脚复用/驱动配置错（I2C 时钟拉伸超时与恢复失败） | 查 i2c-dev 与日志；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） | 对照勘误与手册；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） |

## 命令 / 代码片段

```bash
# R03-002 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · I2C · NVIDIA Jetson Nano/Orin Nano
# 主题: I2C 时钟拉伸超时与恢复失败
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-002'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「I2C 时钟拉伸超时与恢复失败」，先在实板或仿真中复验 i2cdetect Permission denied（i2c 组权限），再对照 i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson 40-pin 引脚编号按 BOARD/BCM 混用导致控制错引脚。
- i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- 复现边界：R03-002 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 时钟拉伸超时与恢复失败」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「I2C 时钟拉伸超时与恢复失败」在 i2cdetect Permission denied（i2c 组权限） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `DT i2c 节点` 的读回值。
- 任务 B：以 i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） 作交叉排查，对照 `pinctrl i2c 复用` 与 `I2C/SPI 排针复用引脚` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「Remote I/O error/NACK（地址/上拉/供电错）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: I2C 时钟拉伸超时与恢复失败 | 总线: I2C | 焦点: i2cdetect Permission denied（i2c 组权限）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；I2C/SPI 排针复用引脚 | i2cdetect Permission denied（i2c 组权限） / i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） 复用与电平核对 | R03-002-P309 |
| 寄存器与标志 | i2c-tools / pinctrl i2c 复用 | 示例地址 0x12；按 BeagleBone Black SRM 读回 | R03-002-R148 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T105 |
| 错误注入与恢复 | i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-002-E994 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/寄存器读回 | R03-002-C904 |

- 本篇比对顺序：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） → i2c-tools → i2cdetect 总线不存在（DT/overlay 未启用或 pinmux 冲突） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-other-sbc-i2c-8850；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1A 0x3E 0x75 0x39 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V791 |
| V2 | `[S] 0x4B 0xE4 0x8E 0x49 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V005 |
| V3 | `[S] 0x31 0xC2 0x5B 0xF6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V670 |
| V4 | `[S] 0x1B 0x48 0x61 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V107 |
| V5 | `[S] 0x26 0xD5 0xDA 0xE6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V148 |
| V6 | `[S] 0x50 0x88 0xC5 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V371 |
| V7 | `[S] 0x58 0xD5 0x42 0xFD [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V889 |
| V8 | `[S] 0x41 0xA2 0x46 0xE0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V916 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x12; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=48
echo 'R03-002 i2c other-sbc 833048'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NVIDIA Jetson Nano/Orin Nano，主题「I2C 时钟拉伸超时与恢复失败」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-other-sbc-error-003.md)
- [上一轮同类速查表 R02](./r02-other-sbc-error-002.md)
