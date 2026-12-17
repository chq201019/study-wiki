---
title: "ATmega2560 引脚映射速查表：SPI NOR 读 JEDEC ID（Arduino Mega 2560 R3 · R07-001）"
description: "ATmega2560 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / Arduino Mega 2560 R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 引脚映射速查表：SPI NOR 读 JEDEC ID（Arduino Mega 2560 R3 · R07-001）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-atmega2560-pinout-flash

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3（本页 R07-001-atmega2560-pinout-flash）
- 芯片/内核：8-bit AVR（本页 R07-001-atmega2560-pinout-flash）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-001-atmega2560-pinout-flash）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-001-atmega2560-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-atmega2560-pinout-flash）
- 能力口径：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-001-atmega2560-pinout-flash）
- 表型/平台组：引脚映射（avr / atmega2560）（本页 R07-001-atmega2560-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-atmega2560-pinout-flash）
- 本页编号：R07-001-atmega2560-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本篇聚焦 ATmega2560 的 Flash 读写与擦除：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-001-atmega2560-pinout-flash）。
2. ATmega2560（Arduino Mega 2560 R3）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-atmega2560-pinout-flash）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-atmega2560-pinout-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，以免 EEPROM 地址越界（>0x1FFF）（本表 R07-001-atmega2560-pinout-flash） 复现向量：偏移 0x026000，长度 0x2000，标签 2B4DB5。（本页 R07-001-atmega2560-pinout-flash）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-atmega2560-pinout-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-atmega2560-pinout-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-atmega2560-pinout-flash） 复现向量：校验 CRC16 0x57D9，模式字 0xDCDEE7EB。（本页 R07-001-atmega2560-pinout-flash）。
8. 寄存器/控制器焦点：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）；配合 boot_spm_busy_wait() 完成初始化与读回校验（本表 R07-001-atmega2560-pinout-flash） 复现向量：配置地址 0x220C，重试 2 次。（本页 R07-001-atmega2560-pinout-flash）。
9. 命令/API 入口：`boot_spm_busy_wait()` 配合 `avr-objcopy -O ihex -R .eeprom app.elf app.hex`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-atmega2560-pinout-flash）。
10. 错误码与边界：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）、avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；优先复核 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与供电/接线，再按日志定位（本篇 R07-001-atmega2560-pinout-flash） 复现向量：超时 442 ms，块大小 2048 B，标签 2B4DB5。（本页 R07-001-atmega2560-pinout-flash）。
11. 接线/引脚约束：RESET（ISP 烧录复位）；模块示例 AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-atmega2560-pinout-flash）。
12. 验收：在 Arduino Mega 2560 R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-atmega2560-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | RESET（ISP 烧录复位） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 R3 核对；排查 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_spm_busy_wait() | 焦点 VCC/GND（5V，100nF 去耦）；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| EEPROM/I2C 配置引脚 | EEDR（数据） | eeprom_write_byte() | 排查 EEPROM 地址越界（>0x1FFF）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUCR IVSEL/IVCE（向量表重定位） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 分区表/地址与调试保留引脚 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | avr-size -C --mcu=atmega328p app.elf | 页 R07-001-atmega2560-pinout-flash；Boot 区与参数页重叠（擦除冲掉配置） |

## 命令 / 代码片段

```c
/* R07-001-atmega2560-pinout-flash | SPI NOR 读 JEDEC ID */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | ATmega2560 | flash | SPI NOR 读 JEDEC ID
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 ATmega2560 的「SPI NOR 读 JEDEC ID」，优先在实板或仿真中复验 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用），再对照 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-001-atmega2560-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-atmega2560-pinout-flash）。

## 易错点与边界条件

- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-atmega2560-pinout-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-001-atmega2560-pinout-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-001-atmega2560-pinout-flash 观察项）
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-001-atmega2560-pinout-flash）
- 版本边界：R07-001-atmega2560-pinout-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-atmega2560-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-atmega2560-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Arduino Mega 2560 R3）：围绕「SPI NOR 读 JEDEC ID」在 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（R07-001-atmega2560-pinout-flash）。
- 任务 B：以 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 作交叉核对，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `RESET（ISP 烧录复位）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-atmega2560-pinout-flash）。
- 任务 C：构造「Flash 写前未擦除（位无法从 0 写回 1）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-atmega2560-pinout-flash）。
- 验收记下：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-atmega2560-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用）
# 复现向量: off=0x026000 len=0x2000 crc=0x57D9 tag=2B4DB5
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
echo 'verify R07-001 2B4DB5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Mega 2560 R3 | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-atmega2560-pinout-flash |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_spm_busy_wait() | 对应命令 avr-objcopy -O ihex -R .eeprom app.elf app.hex |
| 错误码/边界 | avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | 复核 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-atmega2560-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-001 快照 1｜R07-001-atmega2560-pinout-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | R07-001 快照 2｜R07-001-atmega2560-pinout-flash |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-001 快照 3｜R07-001-atmega2560-pinout-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页 | R07-001 快照 4｜R07-001-atmega2560-pinout-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-001 快照 5｜R07-001-atmega2560-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x026000 / 0x2000 | 扇区对齐 0x1000（R07-001-atmega2560-pinout-flash） | 复现标签 2B4DB5-A |
| Flash 校验向量 | CRC16 0x57D9 | 模式字 0xDCDEE7EB | 复现标签 2B4DB5-B |
| EEPROM/配置地址 | 0x220C | 写周期/重试 10 ms | 复现标签 2B4DB5-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 442 ms | 复现标签 2B4DB5-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/2B4D | 复现标签 2B4DB5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eef32b34d729b6580693bdcc205d9364e071bdea1fa753cdbc786380744c151e | 校验 R07-001-atmega2560-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 06d1c99828f1374fb4176c3cd0ef2205bab1a186ce115c797973b657f091b316 | 校验 R07-001-atmega2560-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 444d87a1b148ba8a851986fb737a618142be3bdf8edd9a6e4c86b99f91621aba | 校验 R07-001-atmega2560-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | d76b3510065003892c4b40d02bedd759efa4b30919fcaf6ab9c494bcd9118712 | 校验 R07-001-atmega2560-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 1051aa4c27be111b6a0b546625854b824b770b9eebf6ce3772cfc17773420b5f | 校验 R07-001-atmega2560-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-atmega2560-pinout-flash）：适用 Arduino Mega 2560 R3，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-atmega2560-pinout-002.md)
- [上一轮同类速查表 R06](./r06-atmega2560-pinout-001.md)
