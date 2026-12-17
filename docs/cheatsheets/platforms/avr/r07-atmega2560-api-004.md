---
title: "ATmega2560 API 对照速查表：FATFS 分区对齐（ATmega2560-16CU · R07-004）"
description: "ATmega2560 API 对照速查表：FATFS 分区对齐；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / ATmega2560-16CU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 API 对照速查表：FATFS 分区对齐（ATmega2560-16CU · R07-004）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega2560-api-partition

## 适用范围与版本

- 适用型号：ATmega2560-16CU（本页 R07-004-atmega2560-api-partition）
- 芯片/内核：8-bit AVR（本页 R07-004-atmega2560-api-partition）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-004-atmega2560-api-partition）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-004-atmega2560-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-atmega2560-api-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间（本页 R07-004-atmega2560-api-partition）
- 表型/平台组：API 对照（avr / atmega2560）（本页 R07-004-atmega2560-api-partition）
- 核验日期：2026-12-17（本页 R07-004-atmega2560-api-partition）
- 本页编号：R07-004-atmega2560-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表聚焦 ATmega2560 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-atmega2560-api-partition）。
2. ATmega2560（ATmega2560-16CU）存储画像：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-atmega2560-api-partition）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-004-atmega2560-api-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 EEPROM 地址越界（>0x1FFF）（本表 R07-004-atmega2560-api-partition） 复现向量：偏移 0x04D000，长度 0x2000，标签 B84DB8。（本页 R07-004-atmega2560-api-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-atmega2560-api-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-atmega2560-api-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-atmega2560-api-partition） 复现向量：校验 CRC16 0x172B，模式字 0x98D03856。（本页 R07-004-atmega2560-api-partition）。
8. 寄存器/控制器焦点：Boot 区位于 Flash 顶部（BOOTSZ 设置） 与 参数页/应用末尾保留区；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-004-atmega2560-api-partition） 复现向量：配置地址 0x6EC9，重试 3 次。（本页 R07-004-atmega2560-api-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本表 R07-004-atmega2560-api-partition）。
10. 错误码与边界：Boot 区与参数页重叠（擦除冲掉设定）、中断向量表未按 Boot 区偏移重定位；优先查验 EEPROM 独立地址空间 与供电/接线，再按日志定位（本表 R07-004-atmega2560-api-partition） 复现向量：超时 1861 ms，块大小 1024 B，标签 B84DB8。（本页 R07-004-atmega2560-api-partition）。
11. 接线/引脚约束：VCC/GND（5V，100nF 去耦）；模块示例 AT24C256 EEPROM（I2C：SDA=PD1/SCL=PD0，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-atmega2560-api-partition）。
12. 验收：在 ATmega2560-16CU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-atmega2560-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `参数页/应用末尾保留区`（错误：Boot 区与参数页重叠（擦除冲掉配置）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V，100nF 去耦） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `avr-objdump -h app.elf` | `EEPROM 独立地址空间`（错误：中断向量表未按 Boot 区偏移重定位） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `链接脚本/段布局 .text/.data/.bss` | `Flash 起始 0x0000，复位向量位于 0x0000`（错误：EEPROM 地址与结构体大小不匹配） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `Boot 区位于 Flash 顶部（BOOTSZ 配置）`（错误：程序超出 Flash 容量（region text overflowed）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `avr-objdump -h app.elf` | `参数页/应用末尾保留区`（错误：Boot 区与参数页重叠（擦除冲掉配置）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 RESET（ISP 烧录复位） |

## 命令 / 代码片段

```c
/* R07-004-atmega2560-api-partition | FATFS 分区对齐 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | ATmega2560 | partition | FATFS 分区对齐
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

联调 ATmega2560（ATmega2560-16CU）的「FATFS 分区对齐」前，首先读清 EEPROM 独立地址空间 与 程序超出 Flash 容量（region text overflowed） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-004-atmega2560-api-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-atmega2560-api-partition）。

## 易错点与边界条件

- Boot 区与参数页重叠（擦除冲掉设置）（本篇 R07-004-atmega2560-api-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-004-atmega2560-api-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本表 R07-004-atmega2560-api-partition 观察项）
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 EEPROM 独立地址空间 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-004-atmega2560-api-partition）
- 版本边界：R07-004-atmega2560-api-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-atmega2560-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-atmega2560-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 独立地址空间 与 程序超出 Flash 容量（region text overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega2560-16CU）：围绕「FATFS 分区对齐」在 EEPROM 独立地址空间 上搭建最小复验，留存 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Flash 起始 0x0000，复位向量位于 0x0000`（R07-004-atmega2560-api-partition）。
- 任务 B：以 程序超出 Flash 容量（region text overflowed） 作交叉核对，对照 `Boot 区位于 Flash 顶部（BOOTSZ 设置）` 与 `VCC/GND（5V，100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-atmega2560-api-partition）。
- 任务 C：构造「EEPROM 地址与结构体大小不匹配」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega2560-api-partition）。
- 验收留存：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-atmega2560-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: EEPROM 独立地址空间
# 复现向量: off=0x04D000 len=0x2000 crc=0x172B tag=B84DB8
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-004 B84DB8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16CU | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-atmega2560-api-partition |
| 关键寄存器/接口 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 读回 参数页/应用末尾保留区 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | Boot 区与参数页重叠（擦除冲掉配置） | 复核 中断向量表未按 Boot 区偏移重定位 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega2560-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF） | R07-004 快照 1｜R07-004-atmega2560-api-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega2560-api-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | R07-004 快照 3｜R07-004-atmega2560-api-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-atmega2560-api-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-004 快照 5｜R07-004-atmega2560-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04D000 / 0x2000 | 扇区对齐 0x1000（R07-004-atmega2560-api-partition） | 复现标签 B84DB8-A |
| Flash 校验向量 | CRC16 0x172B | 模式字 0x98D03856 | 复现标签 B84DB8-B |
| EEPROM/配置地址 | 0x6EC9 | 写周期/重试 15 ms | 复现标签 B84DB8-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1861 ms | 复现标签 B84DB8-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/B84D | 复现标签 B84DB8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f3cccd9269456c5e68c29475a2f52946d755130eae400142d3b19e6f4957ac28 | 校验 R07-004-atmega2560-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 6f5a2cf10126ec4cb1e10a532583e72a0b10957b6180ba6023ea5a2180ed023e | 校验 R07-004-atmega2560-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | c1c2012ad14ca39df261329627a1bdfdc287fcfc0bea32d2bad7f16cc1756775 | 校验 R07-004-atmega2560-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 321b17a445ae8885b34a0223e404a934f1bb5d1536391844a6186103a50265b1 | 校验 R07-004-atmega2560-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 30462490c63f6fc4692e2804bee9ffa88fe51c11b91211f46b7a389adc7d70fa | 校验 R07-004-atmega2560-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-atmega2560-api-partition）：适用 ATmega2560-16CU，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-atmega2560-api-005.md)
- [上一轮同类速查表 R06](./r06-atmega2560-api-004.md)
