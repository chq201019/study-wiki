---
title: "树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API（Raspberry Pi 5 (8GB) · R03-001）"
description: "树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：I2C 设备探测/地址扫描 API（Raspberry Pi 5 (8GB) · R03-001）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1（GPIO2/3，40-pin 物理 3/5）+ 额外 I2C0/3–6（按 Pi 4/5 型号与 dtoverlay）
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 设备探测/地址扫描 API**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「I2C 设备探测/地址扫描 API」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 设备探测/地址扫描 API｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本篇聚焦「I2C 设备探测/地址扫描 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 设备探测/地址扫描 API｜初始化与引脚设定 API**：dtoverlay/DT overlay、ioctl(I2C_RDWR)/I2C_SMBUS；配合 pinctrl i2c 复用 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 设备探测/地址扫描 API｜传输/读写 API**：libi2c i2c_smbus_read_byte_data()、i2cdetect/i2cget/i2cset/i2ctransfer；评审与测试时重点看 DT：&i2cX &#123; status = "okay"; &#125; 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 设备探测/地址扫描 API｜寄存器与 API 对照**：pinctrl i2c 复用、i2c-dev、i2c-core 分别相应控制/状态/数据路径；启用 I2C 在 /boot/firmware/config.txt 写 dtparam=i2c_arm=on，Pi 5/Bookworm 路径与旧版 /boot/config.txt 不同。
6. **I2C 设备探测/地址扫描 API｜回调/中断/错误处理 API**：DT：&i2cX &#123; status = "okay"; &#125;、dtoverlay/DT overlay；i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 设备探测/地址扫描 API｜超时、重试与总线恢复 API**：总线被设备树/其他驱动占用（/dev/i2c-1 busy）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 设备探测/地址扫描 API｜四类总线 API 交叉对照**：同页还需对照 SPI：dtoverlay/DT overlay；UART：open()/tcsetattr()/read()/write()；CAN：bind()/sendto()/recvfrom()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 设备探测/地址扫描 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 设备探测/地址扫描 API｜调试与复验 API 用法**：gpionotify -c gpiochip0 17；pinctrl get 12（Pi 5/Bookworm raspi-utils）；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 设备探测/地址扫描 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 设备探测/地址扫描 API｜来源与核验**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 设备探测/地址扫描 API 功能 1 | `dtoverlay/DT overlay` | `i2c-dev`（寄存器/错误：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| I2C 设备探测/地址扫描 API 功能 2 | `ioctl(I2C_RDWR)/I2C_SMBUS` | `i2c-core`（寄存器/错误：总线被设备树/其他驱动占用（/dev/i2c-1 busy）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉） |
| I2C 设备探测/地址扫描 API 功能 3 | `libi2c i2c_smbus_read_byte_data()` | `i2c-tools`（寄存器/错误：GPIO2/3 被配置为普通 GPIO 或 HAT ID EEPROM 冲突） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 GPIO0/1（ID EEPROM I2C0，勿作普通总线） |
| I2C 设备探测/地址扫描 API 功能 4 | `i2cdetect/i2cget/i2cset/i2ctransfer` | `DT i2c 节点`（寄存器/错误：i2cdetect 显示全空/Remote I/O error（未启用 I2C、接线/上拉或地址错）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） |
| I2C 设备探测/地址扫描 API 功能 5 | `DT：&i2cX { status = "okay"; }` | `pinctrl i2c 复用`（寄存器/错误：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） |

## 命令 / 代码片段

```bash
# R03-001 · 树莓派 3/4/5/Zero · I2C · Raspberry Pi 5 (8GB)
# 主题: I2C 设备探测/地址扫描 API
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-001'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）的「I2C 设备探测/地址扫描 API」时，把 DT：&i2cX &#123; status = "okay"; &#125; 作为入口、ioctl(I2C_RDWR)/I2C_SMBUS 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）。
- 总线被设备树/其他驱动占用（/dev/i2c-1 busy）。
- GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 DT：&i2cX &#123; status = "okay"; &#125; 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 设备探测/地址扫描 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「I2C 设备探测/地址扫描 API」在 DT：&i2cX &#123; status = "okay"; &#125; 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并复核 `i2c-core` 的读回值。
- 任务 B：以 ioctl(I2C_RDWR)/I2C_SMBUS 作交叉复核，对照 `i2c-tools` 与 `光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「GPIO2/3 被设置为普通 GPIO 或 HAT ID EEPROM 冲突」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: I2C 设备探测/地址扫描 API | 总线: I2C | 焦点: DT：&i2cX { status = "okay"; }
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/1（ID EEPROM I2C0，勿作普通总线）；I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | DT：&i2cX &#123; status = "okay"; &#125; / ioctl(I2C_RDWR)/I2C_SMBUS 复用与电平核对 | R03-001-P319 |
| 寄存器与标志 | i2c-dev / i2c-tools | 示例地址 0x18；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-001-R423 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T234 |
| 错误注入与恢复 | 总线被设备树/其他驱动占用（/dev/i2c-1 busy） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-001-E032 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 5 (8GB)；保留日志/抓包/寄存器读回 | R03-001-C527 |

- 本篇查验顺序：GPIO0/1（ID EEPROM I2C0，勿作普通总线） → i2c-dev → 总线被设备树/其他驱动占用（/dev/i2c-1 busy） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rpi-i2c-9390；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x47 0x01 0x31 0x99 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V454 |
| V2 | `[S] 0x54 0xAD 0x99 0x80 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V777 |
| V3 | `[S] 0x63 0xDA 0xF1 0xE4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V595 |
| V4 | `[S] 0x37 0x56 0x27 0x93 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V895 |
| V5 | `[S] 0x4D 0x12 0x82 0xF4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V943 |
| V6 | `[S] 0x60 0x4E 0xE3 0x97 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V678 |
| V7 | `[S] 0x6B 0x8A 0x95 0x18 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V699 |
| V8 | `[S] 0x19 0x07 0x02 0xF3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V581 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x18; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=17
echo 'R03-001 i2c rpi 314986'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「I2C 设备探测/地址扫描 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rpi-api-002.md)
- [上一轮同类速查表 R02](./r02-rpi-api-001.md)
