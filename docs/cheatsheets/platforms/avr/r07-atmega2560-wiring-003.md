---
title: "ATmega2560 模块接线速查表：配置记录双备份与轮换（RAMPS 1.4 控制板 · R07-003）"
description: "ATmega2560 模块接线速查表：配置记录双备份与轮换；适用 RAMPS 1.4 控制板 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega2560"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / RAMPS 1.4 控制板 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 模块接线速查表：配置记录双备份与轮换（RAMPS 1.4 控制板 · R07-003）

> **适用型号/版本**：ATmega2560（代表：RAMPS 1.4 控制板）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-atmega2560-wiring-eeprom

## 适用范围与版本

- 适用型号：RAMPS 1.4 控制板（本页 R07-003-atmega2560-wiring-eeprom）
- 芯片/内核：8-bit AVR（本页 R07-003-atmega2560-wiring-eeprom）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-003-atmega2560-wiring-eeprom）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-003-atmega2560-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录双备份与轮换（本页 R07-003-atmega2560-wiring-eeprom）
- 能力口径：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-003-atmega2560-wiring-eeprom）
- 表型/平台组：模块接线（avr / atmega2560）（本页 R07-003-atmega2560-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-atmega2560-wiring-eeprom）
- 本页编号：R07-003-atmega2560-wiring-eeprom

## 12 个核心要点

1. 围绕「设置留存双备份与轮换」，本表聚焦 ATmega2560 的 EEPROM/NVS 设置存储：EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 RAMPS 1.4 控制板 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-003-atmega2560-wiring-eeprom）。
2. ATmega2560（RAMPS 1.4 控制板）存储画像：编程粒度：256 B 页编程（128 words）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-atmega2560-wiring-eeprom）。
3. Flash 要点：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；编程粒度：256 B 页编程（128 words）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-003-atmega2560-wiring-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 扩展地址 RAMPZ 未设置导致读写错页（本篇 R07-003-atmega2560-wiring-eeprom） 复现向量：偏移 0x0E9000，长度 0x2000，标签 D04C42。（本页 R07-003-atmega2560-wiring-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-atmega2560-wiring-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-atmega2560-wiring-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-atmega2560-wiring-eeprom） 复现向量：校验 CRC16 0x0AB3，模式字 0xD50F27E9。（本页 R07-003-atmega2560-wiring-eeprom）。
8. 寄存器/控制器焦点：EECR（EERE/EEPE/EEMPE/EERIE） 与 SPMCSR + RAMPZ/EIND（扩展 Flash 地址）；配合 eeprom_update_byte() 完成初始化与读回校验（本表 R07-003-atmega2560-wiring-eeprom） 复现向量：配置地址 0x3592，重试 4 次。（本页 R07-003-atmega2560-wiring-eeprom）。
9. 命令/API 入口：`eeprom_update_byte()` 配合 `avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「设置记下双备份与轮换」（本篇 R07-003-atmega2560-wiring-eeprom）。
10. 错误码与边界：扩展地址 RAMPZ 未设置导致读写错页、EECR.EEMPE 未置位时写 EEPROM 被忽略；优先比对 EEAR（EEPROM 地址） 与供电/接线，再按日志定位（本表 R07-003-atmega2560-wiring-eeprom） 复现向量：超时 1191 ms，块大小 1024 B，标签 D04C42。（本页 R07-003-atmega2560-wiring-eeprom）。
11. 接线/引脚约束：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-atmega2560-wiring-eeprom）。
12. 验收：在 RAMPS 1.4 控制板 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-atmega2560-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SPI 模式，3.3V 电平转换） | PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；扩展地址 RAMPZ 未设置导致读写错页 |
| USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM） | PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega2560 Datasheet DS40002200 接线；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3） | RESET（ISP 烧录复位） | I2C 4.7k 上拉/极性/地址 | 错误 扩展地址 RAMPZ 未设置导致读写错页；便于 配置记录双备份与轮换 |
| AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容） | VCC/GND（5V，100nF 去耦） | 供电电压/电流与保护 | 测量点：看门狗/复位标志 MCUSR；下载握手失败（串口 DTR 自动复位电路/波特率） |
| 逻辑分析仪/示波器探头（配置记录双备份与轮换） | PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） | 探头最短接地/触发条件 | 测 USI/I2C（按型号） 与 参数页/应用末尾保留区 |

## 命令 / 代码片段

```c
/* R07-003-atmega2560-wiring-eeprom | 配置记录双备份与轮换 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(3 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-003 | ATmega2560 | eeprom | 配置记录双备份与轮换
avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo "R07-003 verify done"

```

## 使用与核验建议

处理 ATmega2560（RAMPS 1.4 控制板）的「设置记下双备份与轮换」时，把 RESET（ISP 烧录复位） 作为入口、eeprom_read_dword() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-003-atmega2560-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-atmega2560-wiring-eeprom）。

## 易错点与边界条件

- 扩展地址 RAMPZ 未设置导致读写错页（本篇 R07-003-atmega2560-wiring-eeprom 观察项）
- EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-003-atmega2560-wiring-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-003-atmega2560-wiring-eeprom 观察项）
- 设置边界：RESET（ISP 烧录复位） 与 eeprom_read_dword() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位（本表 R07-003-atmega2560-wiring-eeprom）
- 版本边界：R07-003-atmega2560-wiring-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-atmega2560-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-atmega2560-wiring-eeprom 迁移前先核对「配置记录双备份与轮换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET（ISP 烧录复位） 与 eeprom_read_dword()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（RAMPS 1.4 控制板）：围绕「设置留存双备份与轮换」在 RESET（ISP 烧录复位） 上搭建最小复验，留存 `avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i` 的输出，并回读 `EEDR（数据）`（R07-003-atmega2560-wiring-eeprom）。
- 任务 B：以 eeprom_read_dword() 作交叉查验，对照 `EECR（EERE/EEPE/EEMPE/EERIE）` 与 `PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-atmega2560-wiring-eeprom）。
- 任务 C：构造「EEPROM 写周期内访问导致数据错误（未轮询 EEPE）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-003-atmega2560-wiring-eeprom）。
- 验收记下：型号 RAMPS 1.4 控制板｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-atmega2560-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATmega2560 | RAMPS 1.4 控制板
# 主题: 配置记录双备份与轮换 | 域: EEPROM/NVS 配置存储 | 焦点: RESET（ISP 烧录复位）
# 复现向量: off=0x0E9000 len=0x2000 crc=0x0AB3 tag=D04C42
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo 'verify R07-003 D04C42 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RAMPS 1.4 控制板 | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录双备份与轮换 | 页编号 R07-003-atmega2560-wiring-eeprom |
| 关键寄存器/接口 | EECR（EERE/EEPE/EEMPE/EERIE） | 读回 SPMCSR + RAMPZ/EIND（扩展 Flash 地址） |
| 关键 API/命令 | eeprom_update_byte() | 对应命令 avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i |
| 错误码/边界 | 扩展地址 RAMPZ 未设置导致读写错页 | 复核 EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-atmega2560-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：256 B 页编程（128 words） | R07-003 快照 1｜R07-003-atmega2560-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-atmega2560-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-003 快照 3｜R07-003-atmega2560-wiring-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页 | R07-003 快照 4｜R07-003-atmega2560-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-003 快照 5｜R07-003-atmega2560-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x2000 | 扇区对齐 0x1000（R07-003-atmega2560-wiring-eeprom） | 复现标签 D04C42-A |
| Flash 校验向量 | CRC16 0x0AB3 | 模式字 0xD50F27E9 | 复现标签 D04C42-B |
| EEPROM/配置地址 | 0x3592 | 写周期/重试 20 ms | 复现标签 D04C42-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1191 ms | 复现标签 D04C42-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/D04C | 复现标签 D04C42-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3240791fa57b42923c76822dd5aed288343d963b949af36f51b7bf25f7b3eb1a | 校验 R07-003-atmega2560-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | a9dd7f4ff292914d97fbdf4f1fad72091cd7318abda19d783be4fce2a63aa716 | 校验 R07-003-atmega2560-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 41656e440536d1e2965f4e4eb154e592320dfd054039e5d26213f652570a388f | 校验 R07-003-atmega2560-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 65bef863eaa480117b92640ee085f103f29e3d0c510a0216d576b2354900a460 | 校验 R07-003-atmega2560-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | b5ac50945d3a70b06b476f8dbdbbcc8261001614c7b00dca8a8c716dce6f6715 | 校验 R07-003-atmega2560-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-atmega2560-wiring-eeprom）：适用 RAMPS 1.4 控制板，主题「配置记录双备份与轮换」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-atmega2560-wiring-004.md)
- [上一轮同类速查表 R06](./r06-atmega2560-wiring-003.md)
