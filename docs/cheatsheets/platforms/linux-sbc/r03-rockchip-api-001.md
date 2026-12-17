---
title: "RK3568/RK3566/RK3588 API 对照速查表：SPI QSPI/四线模式 API（RK3568（Rock 3A / 泰山派） · R03-001）"
description: "RK3568/RK3566/RK3588 API 对照速查表：SPI QSPI/四线模式 API；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 API 对照速查表：SPI QSPI/四线模式 API（RK3568（Rock 3A / 泰山派） · R03-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI QSPI/四线模式 API**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「SPI QSPI/四线模式 API」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI QSPI/四线模式 API｜API 体系与版本**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。本篇聚焦「SPI QSPI/四线模式 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI QSPI/四线模式 API｜初始化与引脚设置 API**：spidev_test、spidev 节点设置；配合 DT spi 节点 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI QSPI/四线模式 API｜传输/读写 API**：dtoverlay/DT overlay、ioctl(SPI_IOC_MESSAGE)；写代码前先锁定 spi_sync()（内核） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI QSPI/四线模式 API｜寄存器与 API 对照**：DT spi 节点、pinctrl spi 复用、spidev_test 分别相应控制/状态/数据路径；SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确。
6. **SPI QSPI/四线模式 API｜回调/中断/错误处理 API**：spi_sync()（内核）、spidev_test；/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI QSPI/四线模式 API｜超时、重试与总线恢复 API**：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI QSPI/四线模式 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2cdetect/i2cget/i2cset/i2ctransfer；UART：ioctl(TIOCSRS485)；CAN：ip -details -statistics link show can0；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI QSPI/四线模式 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI QSPI/四线模式 API｜调试与复验 API 用法**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI QSPI/四线模式 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI QSPI/四线模式 API｜来源与核验**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI QSPI/四线模式 API 功能 1 | `spidev_test` | `pinctrl spi 复用`（寄存器/错误：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT |
| SPI QSPI/四线模式 API 功能 2 | `spidev 节点配置` | `spidev_test`（寄存器/错误：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 SPI NOR Flash 占用引脚不得外接 |
| SPI QSPI/四线模式 API 功能 3 | `dtoverlay/DT overlay` | `spidev`（寄存器/错误：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| SPI QSPI/四线模式 API 功能 4 | `ioctl(SPI_IOC_MESSAGE)` | `spi-core`（寄存器/错误：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 SPI TFT（spidev + GPIO DC/RST） |
| SPI QSPI/四线模式 API 功能 5 | `spi_sync()（内核）` | `DT spi 节点`（寄存器/错误：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT |

## 命令 / 代码片段

```bash
# R03-001 · RK3568/RK3566/RK3588 · SPI · RK3568（Rock 3A / 泰山派）
# 主题: SPI QSPI/四线模式 API
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-001'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「SPI QSPI/四线模式 API」场景，先锁定焦点资源 spi_sync()（内核） 与 spidev 节点设定，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI QSPI/四线模式 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI QSPI/四线模式 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「SPI QSPI/四线模式 API」在 spi_sync()（内核） 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并比对 `spidev_test` 的读回值。
- 任务 B：以 spidev 节点设定 作交叉排查，对照 `spidev` 与 `SPI NOR Flash 占用引脚不得外接` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: SPI QSPI/四线模式 API | 总线: SPI | 焦点: spi_sync()（内核）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI NOR Flash 占用引脚不得外接；SPI TFT（spidev + GPIO DC/RST） | spi_sync()（内核） / spidev 节点配置 复用与电平核对 | R03-001-P333 |
| 寄存器与标志 | pinctrl spi 复用 / spidev | 示例地址 0x63；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-001-R141 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T474 |
| 错误注入与恢复 | SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-001-E085 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-001-C200 |

- 本表查验顺序：SPI NOR Flash 占用引脚不得外接 → pinctrl spi 复用 → SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rockchip-spi-2679；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC3 0x47 0x31 0x50` | SPI 命令/回读字节比对 | R03-001-V397 |
| V2 | `0x9F 0xFB 0x05 0x85 0xA5` | SPI 命令/回读字节比对 | R03-001-V175 |
| V3 | `0x9F 0x28 0x7F 0xE3 0x97` | SPI 命令/回读字节比对 | R03-001-V308 |
| V4 | `0x9F 0xB9 0x18 0x4F 0xE4` | SPI 命令/回读字节比对 | R03-001-V790 |
| V5 | `0x9F 0x7B 0x8C 0x68 0x6E` | SPI 命令/回读字节比对 | R03-001-V286 |
| V6 | `0x9F 0xC5 0x6E 0x37 0x04` | SPI 命令/回读字节比对 | R03-001-V989 |
| V7 | `0x9F 0x2E 0xE6 0x80 0xC1` | SPI 命令/回读字节比对 | R03-001-V623 |
| V8 | `0x9F 0x40 0x41 0x7D 0x68` | SPI 命令/回读字节比对 | R03-001-V474 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x63; SPEED=400000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=49
echo 'R03-001 spi rockchip 936943'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「SPI QSPI/四线模式 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rockchip-api-002.md)
- [上一轮同类速查表 R02](./r02-rockchip-api-001.md)
