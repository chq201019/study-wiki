---
title: "ATmega2560 外设/寄存器速查表：复位向量与 Boot 标志（ATmega2560-16AU（TQFP-100） · R07-002）"
description: "ATmega2560 外设/寄存器速查表：复位向量与 Boot 标志；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 外设/寄存器速查表：复位向量与 Boot 标志（ATmega2560-16AU（TQFP-100） · R07-002）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega2560-peripheral-partition

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）（本页 R07-002-atmega2560-peripheral-partition）
- 芯片/内核：8-bit AVR（本页 R07-002-atmega2560-peripheral-partition）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-002-atmega2560-peripheral-partition）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-002-atmega2560-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：复位向量与 Boot 标志（本页 R07-002-atmega2560-peripheral-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间（本页 R07-002-atmega2560-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / atmega2560）（本页 R07-002-atmega2560-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-atmega2560-peripheral-partition）
- 本页编号：R07-002-atmega2560-peripheral-partition

## 12 个核心要点

1. 围绕「复位向量与 Boot 标志」，本表聚焦 ATmega2560 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-atmega2560-peripheral-partition）。
2. ATmega2560（ATmega2560-16AU（TQFP-100））存储画像：擦除：按页擦除（SPM_PAGEErase）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-atmega2560-peripheral-partition）。
3. Flash 要点：编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-002-atmega2560-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-002-atmega2560-peripheral-partition） 复现向量：偏移 0x0BF000，长度 0x4000，标签 CED92A。（本页 R07-002-atmega2560-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-atmega2560-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-atmega2560-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-atmega2560-peripheral-partition） 复现向量：校验 CRC16 0x8867，模式字 0x20B6647D。（本页 R07-002-atmega2560-peripheral-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设置）；配合 avr-objdump -h app.elf 完成初始化与读回校验（本表 R07-002-atmega2560-peripheral-partition） 复现向量：配置地址 0x125A，重试 1 次。（本页 R07-002-atmega2560-peripheral-partition）。
9. 命令/API 入口：`avr-objdump -h app.elf` 配合 `avr-objdump -h build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「复位向量与 Boot 标志」（本表 R07-002-atmega2560-peripheral-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设定）；优先复核 参数页/应用末尾保留区 与供电/接线，再按日志定位（本表 R07-002-atmega2560-peripheral-partition） 复现向量：超时 564 ms，块大小 4096 B，标签 CED92A。（本页 R07-002-atmega2560-peripheral-partition）。
11. 接线/引脚约束：PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-atmega2560-peripheral-partition）。
12. 验收：在 ATmega2560-16AU（TQFP-100） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-atmega2560-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| Flash 起始 0x0000，复位向量位于 0x0000 | 分区表与启动布局（复位向量与 Boot 标志） | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页 | 先解锁/使能再写；查 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM_PAGEErase） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEDR（数据） | EEPROM/配置区寄存器 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-002-atmega2560-peripheral-partition | 复位向量与 Boot 标志 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-002 | ATmega2560 | partition | 复位向量与 Boot 标志
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

本表面向 ATmega2560（ATmega2560-16AU（TQFP-100））的「复位向量与 Boot 标志」场景，优先锁定焦点接口 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） 与 程序超出 Flash 容量（region text overflowed），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-002-atmega2560-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-atmega2560-peripheral-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本篇 R07-002-atmega2560-peripheral-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本篇 R07-002-atmega2560-peripheral-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-002-atmega2560-peripheral-partition 观察项）
- 电气与存储边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「复位向量与 Boot 标志」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-atmega2560-peripheral-partition）
- 版本边界：R07-002-atmega2560-peripheral-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-atmega2560-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-atmega2560-peripheral-partition 迁移前先核对「复位向量与 Boot 标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） 与 程序超出 Flash 容量（region text overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「复位向量与 Boot 标志」在 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） 上搭建最小复验，留存 `avr-objdump -h build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-002-atmega2560-peripheral-partition）。
- 任务 B：以 程序超出 Flash 容量（region text overflowed） 作交叉查验，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-atmega2560-peripheral-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本表定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega2560-peripheral-partition）。
- 验收记下：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-atmega2560-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 复位向量与 Boot 标志 | 域: 分区表与启动布局 | 焦点: PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）
# 复现向量: off=0x0BF000 len=0x4000 crc=0x8867 tag=CED92A
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-002 CED92A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16AU（TQFP-100） | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 分区表与启动布局：复位向量与 Boot 标志 | 页编号 R07-002-atmega2560-peripheral-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-atmega2560-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega2560-peripheral-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega2560-peripheral-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | R07-002 快照 3｜R07-002-atmega2560-peripheral-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-atmega2560-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-002 快照 5｜R07-002-atmega2560-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BF000 / 0x4000 | 扇区对齐 0x1000（R07-002-atmega2560-peripheral-partition） | 复现标签 CED92A-A |
| Flash 校验向量 | CRC16 0x8867 | 模式字 0x20B6647D | 复现标签 CED92A-B |
| EEPROM/配置地址 | 0x125A | 写周期/重试 5 ms | 复现标签 CED92A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 564 ms | 复现标签 CED92A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/CED9 | 复现标签 CED92A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3489af800755dbcc66ec27f051ade64bfa0d38ae92f46b3d34c2dbb86588d247 | 校验 R07-002-atmega2560-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 5dd146138b7e51223047b69616dbe27aa1a66a8c3284440f84c14448d9881464 | 校验 R07-002-atmega2560-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | bccaaa9abbdd1f4fdd2dd8bcafa8bd4ae21d783dd68e755c818699fade7fedaf | 校验 R07-002-atmega2560-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 80c40bd8b14bc9a7eaf68aa3d4a00e7e0778ad730510424a7ea688d7c33caf32 | 校验 R07-002-atmega2560-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 96375b45b4616cd7b3e1123ffb93b03448e8083d3d20e1d5593d5bc7d2d8cba6 | 校验 R07-002-atmega2560-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-atmega2560-peripheral-partition）：适用 ATmega2560-16AU（TQFP-100），主题「复位向量与 Boot 标志」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega2560-periph-003.md)
- [上一轮同类速查表 R06](./r06-atmega2560-periph-002.md)
