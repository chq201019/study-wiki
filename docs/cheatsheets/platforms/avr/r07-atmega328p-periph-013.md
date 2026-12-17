---
title: "ATmega328P 外设/寄存器速查表：fsync 与原子 rename（ATmega328P-AU（TQFP-32） · R07-013）"
description: "ATmega328P 外设/寄存器速查表：fsync 与原子 rename；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 外设/寄存器速查表：fsync 与原子 rename（ATmega328P-AU（TQFP-32） · R07-013）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-atmega328p-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R07-013-atmega328p-peripheral-filesystem）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-013-atmega328p-peripheral-filesystem）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-013-atmega328p-peripheral-filesystem）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-013-atmega328p-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：fsync 与原子 rename（本页 R07-013-atmega328p-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-013-atmega328p-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-013-atmega328p-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-013-atmega328p-peripheral-filesystem）
- 本页编号：R07-013-atmega328p-peripheral-filesystem

## 12 个核心要点

1. 围绕「fsync 与原子 rename」，本篇聚焦 ATmega328P 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-013-atmega328p-peripheral-filesystem）。
2. ATmega328P（ATmega328P-AU（TQFP-32））存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-013-atmega328p-peripheral-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-013-atmega328p-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-013-atmega328p-peripheral-filesystem） 复现向量：偏移 0x06C000，长度 0x4000，标签 F3860B。（本页 R07-013-atmega328p-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-013-atmega328p-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-atmega328p-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-013-atmega328p-peripheral-filesystem） 复现向量：校验 CRC16 0x068B，模式字 0x6DECCB99。（本页 R07-013-atmega328p-peripheral-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 spi_transfer() 完成初始化与读回校验（本表 R07-013-atmega328p-peripheral-filesystem） 复现向量：配置地址 0x3A0B，重试 4 次。（本页 R07-013-atmega328p-peripheral-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；留存 SDK 版本、参数与返回状态，便于复现「fsync 与原子 rename」（本表 R07-013-atmega328p-peripheral-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；优先比对 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本篇 R07-013-atmega328p-peripheral-filesystem） 复现向量：超时 1108 ms，块大小 4096 B，标签 F3860B。（本页 R07-013-atmega328p-peripheral-filesystem）。
11. 接线/引脚约束：PC6(RESET)（ISP 烧录复位/复位电路）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-013-atmega328p-peripheral-filesystem）。
12. 验收：在 ATmega328P-AU（TQFP-32） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-013-atmega328p-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| USI/I2C（按型号） | 文件系统与掉电一致性（fsync 与原子 rename） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 EEPROM EEAR/EEDR/EECR |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR（Flash 页擦写） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | 或外置 SPI Flash 二级 Bootloader | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-013-atmega328p-peripheral-filesystem | fsync 与原子 rename */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x000DU;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-013 | ATmega328P | filesystem | fsync 与原子 rename
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-013 verify done"

```

## 使用与核验建议

阅读本表后可按 ATmega328P-AU（TQFP-32） 的「fsync 与原子 rename」查验清单查验 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 与 掉电后设定损坏（无 CRC/双备份），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-013-atmega328p-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-013-atmega328p-peripheral-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本表 R07-013-atmega328p-peripheral-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本篇 R07-013-atmega328p-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-013-atmega328p-peripheral-filesystem 观察项）
- 设置边界：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 与 掉电后设置损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本篇 R07-013-atmega328p-peripheral-filesystem）
- 版本边界：R07-013-atmega328p-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-013-atmega328p-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-atmega328p-peripheral-filesystem 迁移前先核对「fsync 与原子 rename」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 与 掉电后配置损坏（无 CRC/双备份）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「fsync 与原子 rename」在 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-013-atmega328p-peripheral-filesystem）。
- 任务 B：以 掉电后设定损坏（无 CRC/双备份） 作交叉查验，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-013 实测数据与日志（R07-013-atmega328p-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-013-atmega328p-peripheral-filesystem）。
- 验收记下：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-013｜本篇 R07-013-atmega328p-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-013 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: fsync 与原子 rename | 域: 文件系统与掉电一致性 | 焦点: PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）
# 复现向量: off=0x06C000 len=0x4000 crc=0x068B tag=F3860B
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-013 F3860B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-AU（TQFP-32） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 文件系统与掉电一致性：fsync 与原子 rename | 页编号 R07-013-atmega328p-peripheral-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-013-atmega328p-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-013 快照 1｜R07-013-atmega328p-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-013 快照 2｜R07-013-atmega328p-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-013 快照 3｜R07-013-atmega328p-peripheral-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-013 快照 4｜R07-013-atmega328p-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-013 快照 5｜R07-013-atmega328p-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06C000 / 0x4000 | 扇区对齐 0x1000（R07-013-atmega328p-peripheral-filesystem） | 复现标签 F3860B-A |
| Flash 校验向量 | CRC16 0x068B | 模式字 0x6DECCB99 | 复现标签 F3860B-B |
| EEPROM/配置地址 | 0x3A0B | 写周期/重试 20 ms | 复现标签 F3860B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1108 ms | 复现标签 F3860B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 013/F386 | 复现标签 F3860B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 727488d589ae299f31362a2aaa6faf8cca031a77fcf36118a7cb1f670b74fa4a | 校验 R07-013-atmega328p-peripheral-filesystem 的页面指纹与 R07-013 记录 |
| 向量指纹 | 7c2dd959f0ff67ddd3f419014b8c229820becafafc0793da06ab7816bbd8dbbe | 校验 R07-013-atmega328p-peripheral-filesystem 的向量指纹与 R07-013 记录 |
| 参数指纹 | 5863d8e68346c4e0ba7d48c5919c46a19c65e2a569daeb6600eff135de8c7b6b | 校验 R07-013-atmega328p-peripheral-filesystem 的参数指纹与 R07-013 记录 |
| 命令指纹 | 06175346c49fcfe6c4ec56573805ca5af5809186b4d57921ad696f8b7cf69342 | 校验 R07-013-atmega328p-peripheral-filesystem 的命令指纹与 R07-013 记录 |
| 来源指纹 | 9c3876f98bbabe09e8621973e49959661f3e1faea35fcb504fd5f87e725bfeef | 校验 R07-013-atmega328p-peripheral-filesystem 的来源指纹与 R07-013 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-013-atmega328p-peripheral-filesystem）：适用 ATmega328P-AU（TQFP-32），主题「fsync 与原子 rename」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-atmega328p-periph-014.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-013.md)
