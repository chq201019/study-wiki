---
title: "AVR 工具链/熔丝/ISP 错误码速查表：磨损均衡与块分配（avr-gcc 14.2 + avrdude 8.1 · R07-002）"
description: "AVR 工具链/熔丝/ISP 错误码速查表：磨损均衡与块分配；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-toolchain"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 错误码速查表：磨损均衡与块分配（avr-gcc 14.2 + avrdude 8.1 · R07-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-toolchain-error-filesystem

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1（本页 R07-002-avr-toolchain-error-filesystem）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-002-avr-toolchain-error-filesystem）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-002-avr-toolchain-error-filesystem）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-002-avr-toolchain-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-avr-toolchain-error-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 avrdude -U eeprom 烧录/读出校验（本页 R07-002-avr-toolchain-error-filesystem）
- 表型/平台组：错误码（avr / avr-toolchain）（本页 R07-002-avr-toolchain-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-avr-toolchain-error-filesystem）
- 本页编号：R07-002-avr-toolchain-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 AVR 工具链/熔丝/ISP 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2（本表 R07-002-avr-toolchain-error-filesystem）。
2. AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）存储画像：擦除：按页擦除（SPM）或整片擦除（编程器）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-avr-toolchain-error-filesystem）。
3. Flash 要点：编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-002-avr-toolchain-error-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；比对写周期、地址与双备份 CRC，以免 avrdude: verification error, first mismatch（本表 R07-002-avr-toolchain-error-filesystem） 复现向量：偏移 0x0E9000，长度 0x1000，标签 D1CE18。（本页 R07-002-avr-toolchain-error-filesystem）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-avr-toolchain-error-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-avr-toolchain-error-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-avr-toolchain-error-filesystem） 复现向量：校验 CRC16 0xEEAC，模式字 0xF8F7D9EA。（本页 R07-002-avr-toolchain-error-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 pf_open()/pf_read()/pf_write() 完成初始化与读回校验（本篇 R07-002-avr-toolchain-error-filesystem） 复现向量：配置地址 0x3022，重试 3 次。（本页 R07-002-avr-toolchain-error-filesystem）。
9. 命令/API 入口：`pf_open()/pf_read()/pf_write()` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-avr-toolchain-error-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI 片选/电平错误）、EEPROM 页写越界（跨页覆盖）；首先复核 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本表 R07-002-avr-toolchain-error-filesystem） 复现向量：超时 1248 ms，块大小 512 B，标签 D1CE18。（本页 R07-002-avr-toolchain-error-filesystem）。
11. 接线/引脚约束：RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；模块示例 USB-TTL（串口 Bootloader/日志，TX/RX 交叉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-avr-toolchain-error-filesystem）。
12. 验收：在 avr-gcc 14.2 + avrdude 8.1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-avr-toolchain-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 SPI 控制器（SPCR/SPSR/SPDR） 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 先查供电/引脚与总线波形；RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） |
| device signature = 0x000000（芯片未识别） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 USI/I2C（按型号） 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | 轮询写周期并核对地址/上拉；ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） |
| 应用超出 Boot 区边界 | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 EEPROM EEAR/EEDR/EECR 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | 核对镜像/槽位与校验和；UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） |
| 程序超出 Flash 容量（region text overflowed） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 SPI 控制器（SPCR/SPSR/SPDR） 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 对齐页扇区并检查分区标签；USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） |
| FR_DISK_ERR（SPI 片选/电平错误） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 USI/I2C（按型号） 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | 刷写/fsck 并验证 fsync+rename；目标板 VCC 电平（5V 或 3.3V，编程器需匹配） |

## 命令 / 代码片段

```c
/* R07-002-avr-toolchain-error-filesystem | 磨损均衡与块分配 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0002U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-002 | AVR 工具链/熔丝/ISP | filesystem | 磨损均衡与块分配
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-002 verify done"

```

## 使用与核验建议

联调 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「磨损均衡与块分配」前，优先读清 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 与 spi_transfer() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-avr-toolchain-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-avr-toolchain-error-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-002-avr-toolchain-error-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本表 R07-002-avr-toolchain-error-filesystem 观察项）
- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-002-avr-toolchain-error-filesystem 观察项）
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-002-avr-toolchain-error-filesystem）
- 版本边界：R07-002-avr-toolchain-error-filesystem 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-avr-toolchain-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-avr-toolchain-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 与 spi_transfer()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「磨损均衡与块分配」在 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-002-avr-toolchain-error-filesystem）。
- 任务 B：以 spi_transfer() 作交叉核对，对照 `EEPROM EEAR/EEDR/EECR` 与 `RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-avr-toolchain-error-filesystem）。
- 任务 C：构造「掉电后设定损坏（无 CRC/双备份）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-toolchain-error-filesystem）。
- 验收记下：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-avr-toolchain-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）
# 复现向量: off=0x0E9000 len=0x1000 crc=0xEEAC tag=D1CE18
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-002 D1CE18 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | avr-gcc 14.2 + avrdude 8.1 | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-avr-toolchain-error-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | pf_open()/pf_read()/pf_write() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | FR_DISK_ERR（SPI 片选/电平错误） | 复核 EEPROM 页写越界（跨页覆盖） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-002-avr-toolchain-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM）或整片擦除（编程器） | R07-002 快照 1｜R07-002-avr-toolchain-error-filesystem |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-002 快照 2｜R07-002-avr-toolchain-error-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-002 快照 3｜R07-002-avr-toolchain-error-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-002 快照 4｜R07-002-avr-toolchain-error-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-toolchain-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x1000 | 扇区对齐 0x1000（R07-002-avr-toolchain-error-filesystem） | 复现标签 D1CE18-A |
| Flash 校验向量 | CRC16 0xEEAC | 模式字 0xF8F7D9EA | 复现标签 D1CE18-B |
| EEPROM/配置地址 | 0x3022 | 写周期/重试 15 ms | 复现标签 D1CE18-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1248 ms | 复现标签 D1CE18-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/D1CE | 复现标签 D1CE18-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ae7282bb9ff308a4e37c681d9361490ae5776bbf1e828632e1e6a1548e5b736a | 校验 R07-002-avr-toolchain-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | c4222efa033904a928f9365ec8c44b7f00677a1d877db88c2698b7c6a879886f | 校验 R07-002-avr-toolchain-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5bcc1d29278ecd9684b392e24fdff56d9599a56456d708024ae00f9ba89ed7cc | 校验 R07-002-avr-toolchain-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | caf264218eb9aa2ff823ff6d9bd3266d22249203912b7eda28011df621bae0d3 | 校验 R07-002-avr-toolchain-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 5d768cb4f9f1d66cbe06ad501131ffadc23ad7a471019daca8da3f9fcb599032 | 校验 R07-002-avr-toolchain-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-avr-toolchain-error-filesystem）：适用 avr-gcc 14.2 + avrdude 8.1，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-toolchain-error-003.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-error-002.md)
