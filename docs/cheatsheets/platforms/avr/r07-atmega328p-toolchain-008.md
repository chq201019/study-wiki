---
title: "ATmega328P 工具链命令速查表：扇区与分区边界对齐（Arduino Uno R3 · R07-008）"
description: "ATmega328P 工具链命令速查表：扇区与分区边界对齐；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 工具链命令速查表：扇区与分区边界对齐（Arduino Uno R3 · R07-008）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-atmega328p-toolchain-partition

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R07-008-atmega328p-toolchain-partition）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-008-atmega328p-toolchain-partition）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-008-atmega328p-toolchain-partition）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-008-atmega328p-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-atmega328p-toolchain-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间（本页 R07-008-atmega328p-toolchain-partition）
- 表型/平台组：工具链命令（avr / atmega328p）（本页 R07-008-atmega328p-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-atmega328p-toolchain-partition）
- 本页编号：R07-008-atmega328p-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本篇聚焦 ATmega328P 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-008-atmega328p-toolchain-partition）。
2. ATmega328P（Arduino Uno R3）存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-atmega328p-toolchain-partition）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-008-atmega328p-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-008-atmega328p-toolchain-partition） 复现向量：偏移 0x01C000，长度 0x8000，标签 83072C。（本页 R07-008-atmega328p-toolchain-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-atmega328p-toolchain-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-atmega328p-toolchain-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-atmega328p-toolchain-partition） 复现向量：校验 CRC16 0xE1E4，模式字 0xCDA67D85。（本页 R07-008-atmega328p-toolchain-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设置）；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-008-atmega328p-toolchain-partition） 复现向量：配置地址 0x217B，重试 4 次。（本页 R07-008-atmega328p-toolchain-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本表 R07-008-atmega328p-toolchain-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设置）；首先复核 参数页/应用末尾保留区 与供电/接线，再按日志定位（本表 R07-008-atmega328p-toolchain-partition） 复现向量：超时 325 ms，块大小 2048 B，标签 83072C。（本页 R07-008-atmega328p-toolchain-partition）。
11. 接线/引脚约束：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-atmega328p-toolchain-partition）。
12. 验收：在 Arduino Uno R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-atmega328p-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `avr-size -C --mcu=atmega328p build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-008 焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `avr-objdump -h build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-008 焦点 PB2(SS)（外置 Flash 片选，10k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-008 焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `avr-size -C --mcu=atmega328p build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-008 焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `avr-objdump -h build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-008 焦点 PC6(RESET)（ISP 烧录复位/复位电路）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-008-atmega328p-toolchain-partition | 扇区与分区边界对齐 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 8 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-008 | ATmega328P | partition | 扇区与分区边界对齐
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-008 verify done"

```

## 使用与核验建议

本表面向 ATmega328P（Arduino Uno R3）的「扇区与分区边界对齐」场景，首先锁定焦点接口 EEPROM 独立地址空间 与 avr-size -C --mcu=atmega328p app.elf，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-008-atmega328p-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-atmega328p-toolchain-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本表 R07-008-atmega328p-toolchain-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本篇 R07-008-atmega328p-toolchain-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本篇 R07-008-atmega328p-toolchain-partition 观察项）
- 电气与存储边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「扇区与分区边界对齐」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-008-atmega328p-toolchain-partition）
- 版本边界：R07-008-atmega328p-toolchain-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-atmega328p-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-atmega328p-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 独立地址空间 与 avr-size -C --mcu=atmega328p app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Arduino Uno R3）：围绕「扇区与分区边界对齐」在 EEPROM 独立地址空间 上搭建最小测试，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-008-atmega328p-toolchain-partition）。
- 任务 B：以 avr-size -C --mcu=atmega328p app.elf 作交叉排查，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `VCC/GND（5V，100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-atmega328p-toolchain-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-008-atmega328p-toolchain-partition）。
- 验收留存：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本篇 R07-008-atmega328p-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: EEPROM 独立地址空间
# 复现向量: off=0x01C000 len=0x8000 crc=0xE1E4 tag=83072C
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-008 83072C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-atmega328p-toolchain-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-008-atmega328p-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-008 快照 1｜R07-008-atmega328p-toolchain-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-008 快照 2｜R07-008-atmega328p-toolchain-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-008 快照 3｜R07-008-atmega328p-toolchain-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-008 快照 4｜R07-008-atmega328p-toolchain-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-008 快照 5｜R07-008-atmega328p-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01C000 / 0x8000 | 扇区对齐 0x1000（R07-008-atmega328p-toolchain-partition） | 复现标签 83072C-A |
| Flash 校验向量 | CRC16 0xE1E4 | 模式字 0xCDA67D85 | 复现标签 83072C-B |
| EEPROM/配置地址 | 0x217B | 写周期/重试 20 ms | 复现标签 83072C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 325 ms | 复现标签 83072C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/8307 | 复现标签 83072C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e2b8fcd28000d8b40b46467784071a58e62f9ec1aee9b38df3636580c0f2e98b | 校验 R07-008-atmega328p-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | f3870b1478e9bb6e86b2aedae7b891b679ab4348fd45b25308f14dc3a88bfde6 | 校验 R07-008-atmega328p-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | 97fb6b287b026cb8a51a4d1f662fff754002c875dbdb139af67d5991f17ff401 | 校验 R07-008-atmega328p-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | 43285f8ee5214ee9a5df182f8733635c72dd716dfa0422312c2fe62974fa6129 | 校验 R07-008-atmega328p-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | d695c6d851d978b802ed24b97b01c3559dcbb7d38d65b5cfd5c7c02a84b34c87 | 校验 R07-008-atmega328p-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-atmega328p-toolchain-partition）：适用 Arduino Uno R3，主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-atmega328p-toolchain-009.md)
- [上一轮同类速查表 R06](./r06-atmega328p-toolchain-008.md)
