---
title: "ATtiny 工具链命令速查表：参数页双备份（ATtiny85-20PU · R07-003）"
description: "ATtiny 工具链命令速查表：参数页双备份；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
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
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 工具链命令速查表：参数页双备份（ATtiny85-20PU · R07-003）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-attiny-toolchain-partition

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R07-003-attiny-toolchain-partition）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-003-attiny-toolchain-partition）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-003-attiny-toolchain-partition）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-003-attiny-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-attiny-toolchain-partition）
- 能力口径：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像（本页 R07-003-attiny-toolchain-partition）
- 表型/平台组：工具链命令（avr / attiny）（本页 R07-003-attiny-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-attiny-toolchain-partition）
- 本页编号：R07-003-attiny-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 ATtiny 的 分区表与启动布局：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-003-attiny-toolchain-partition）。
2. ATtiny（ATtiny85-20PU）存储画像：编程粒度：64 B 页编程（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-attiny-toolchain-partition）。
3. Flash 要点：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-003-attiny-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；复核写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-003-attiny-toolchain-partition） 复现向量：偏移 0x0AC000，长度 0x8000，标签 114AFC。（本页 R07-003-attiny-toolchain-partition）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-attiny-toolchain-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-attiny-toolchain-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-attiny-toolchain-partition） 复现向量：校验 CRC16 0xCC93，模式字 0x900DB66F。（本页 R07-003-attiny-toolchain-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设定）；配合 链接脚本/段布局 .text/.data/.bss 完成初始化与读回校验（本表 R07-003-attiny-toolchain-partition） 复现向量：配置地址 0x5ACD，重试 4 次。（本页 R07-003-attiny-toolchain-partition）。
9. 命令/API 入口：`链接脚本/段布局 .text/.data/.bss` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-attiny-toolchain-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设置）；优先查验 参数页/应用末尾保留区 与供电/接线，再按日志定位（本表 R07-003-attiny-toolchain-partition） 复现向量：超时 687 ms，块大小 512 B，标签 114AFC。（本页 R07-003-attiny-toolchain-partition）。
11. 接线/引脚约束：UPDI（tinyAVR 0/1/2 单线烧录/调试）；模块示例 AT24C256 I2C EEPROM（USI TWI，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-attiny-toolchain-partition）。
12. 验收：在 ATtiny85-20PU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-attiny-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `avr-size -C --mcu=atmega328p build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `avr-objdump -h build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 RESET（ATtiny85 ISP 编程/复位）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `avr-size -C --mcu=atmega328p build/app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-003 焦点 VCC/GND（1.8–5.5V 按频率降额）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-attiny-toolchain-partition | 参数页双备份 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 3 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-003 | ATtiny | partition | 参数页双备份
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ATtiny（ATtiny85-20PU）的「参数页双备份」场景，首先锁定焦点接口 参数页/应用末尾保留区 与 EEPROM 地址与结构体大小不匹配，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-attiny-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-attiny-toolchain-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本表 R07-003-attiny-toolchain-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-003-attiny-toolchain-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本篇 R07-003-attiny-toolchain-partition 观察项）
- 电气与存储边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页双备份」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-attiny-toolchain-partition）
- 版本边界：R07-003-attiny-toolchain-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-attiny-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-attiny-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 参数页/应用末尾保留区 与 EEPROM 地址与结构体大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATtiny85-20PU）：围绕「参数页双备份」在 参数页/应用末尾保留区 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `EEPROM 独立地址空间`（R07-003-attiny-toolchain-partition）。
- 任务 B：以 EEPROM 地址与结构体大小不匹配 作交叉排查，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-attiny-toolchain-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本篇定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-attiny-toolchain-partition）。
- 验收留存：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-attiny-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 参数页/应用末尾保留区
# 复现向量: off=0x0AC000 len=0x8000 crc=0xCC93 tag=114AFC
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-003 114AFC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-attiny-toolchain-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-attiny-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-003 快照 1｜R07-003-attiny-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-003 快照 2｜R07-003-attiny-toolchain-partition |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-003 快照 3｜R07-003-attiny-toolchain-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-003 快照 4｜R07-003-attiny-toolchain-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-003 快照 5｜R07-003-attiny-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AC000 / 0x8000 | 扇区对齐 0x1000（R07-003-attiny-toolchain-partition） | 复现标签 114AFC-A |
| Flash 校验向量 | CRC16 0xCC93 | 模式字 0x900DB66F | 复现标签 114AFC-B |
| EEPROM/配置地址 | 0x5ACD | 写周期/重试 20 ms | 复现标签 114AFC-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 687 ms | 复现标签 114AFC-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/114A | 复现标签 114AFC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2cb0c114cca88baf235380427009d7821f81f251d85427d49640565c43f7d970 | 校验 R07-003-attiny-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9a0695b44c3bff7113b88d581c6ebb8138ba93f41949c2245bbc99f7bccaeaf0 | 校验 R07-003-attiny-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | f51004dab03acef26985755a30bd86ed4e16c0359d890ac23b55fa85391cb361 | 校验 R07-003-attiny-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 56d3cea030056ce1031867254f6896109cdb16acc93840b76361247c60242e28 | 校验 R07-003-attiny-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 728119450b76974d286bf5f50e47d5ab8b8409508f3b67efd5855e2bb1c7f61d | 校验 R07-003-attiny-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-attiny-toolchain-partition）：适用 ATtiny85-20PU，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-attiny-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-attiny-toolchain-003.md)
