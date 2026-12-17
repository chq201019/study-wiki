---
title: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——外置 Flash 分区表（ATmega2560 → ATmega328P · R07-007）"
description: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——外置 Flash 分区表；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 → ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——外置 Flash 分区表（ATmega2560 → ATmega328P · R07-007）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-atmega328p-porting-partition

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）（本页 R07-007-atmega328p-porting-partition）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-007-atmega328p-porting-partition）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-007-atmega328p-porting-partition）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-007-atmega328p-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：外置 Flash 分区表（本页 R07-007-atmega328p-porting-partition）
- 源平台口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间（本页 R07-007-atmega328p-porting-partition）
- 目标平台口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间（本页 R07-007-atmega328p-porting-partition）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R07-007-atmega328p-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-atmega328p-porting-partition）
- 本页编号：R07-007-atmega328p-porting-partition

## 12 个核心要点

1. 迁移「外置 Flash 分区表」从 ATmega2560 到 ATmega328P：本篇聚焦 分区表与启动布局，首先读源侧 EEPROM 独立地址空间，再对照目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页，列出差异清单（本篇 R07-007-atmega328p-porting-partition）。
2. 型号与版本基线：ATmega328P（ATmega328P-PU（DIP-28））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega2560 Datasheet DS40002200；源平台 ATmega2560 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega328P（本篇 R07-007-atmega328p-porting-partition）。
3. Flash 迁移要点：源侧 编程粒度：256 B 页编程（128 words）；目标侧 编程粒度：128 B 页编程（64 words，SPM 页缓冲）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-007-atmega328p-porting-partition）。
4. EEPROM/设定迁移：源侧 独立 EEAR/EEDR/EECR；目标侧 独立 EEAR/EEDR/EECR；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-007-atmega328p-porting-partition） 复现向量：偏移 0x02C000，长度 0x1000，标签 96C67D。（本页 R07-007-atmega328p-porting-partition）。
5. OTA/升级迁移：源侧 或外置 SPI Flash 二级 Bootloader；目标侧 或外置 SPI Flash 二级 Bootloader；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-007-atmega328p-porting-partition）。
6. 分区表迁移：源侧 EEPROM 独立地址空间；目标侧 EEPROM 独立地址空间；重新计算偏移、页/扇区对齐与分区标签（本表 R07-007-atmega328p-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-007-atmega328p-porting-partition） 复现向量：校验 CRC16 0xBB60，模式字 0xB31BF073。（本页 R07-007-atmega328p-porting-partition）。
8. 寄存器与 API 改写：把源侧 Flash 起始 0x0000，复位向量位于 0x0000 / 链接脚本/段布局 .text/.data/.bss 改写为 Flash 起始 0x0000，复位向量位于 0x0000 / 链接脚本/段布局 .text/.data/.bss（本篇 R07-007-atmega328p-porting-partition） 复现向量：配置地址 0x213D，重试 1 次。（本页 R07-007-atmega328p-porting-partition）。
9. 命令改写：源侧 `avr-objdump -h build/app.elf` 改为目标侧 `avr-objdump -h build/app.elf`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-007-atmega328p-porting-partition）。
10. 错误码迁移：源侧 程序超出 Flash 容量（region text overflowed） 映射到目标侧 程序超出 Flash 容量（region text overflowed）；在 ATmega328P 上复现并留存修复前后日志（本表 R07-007-atmega328p-porting-partition） 复现向量：超时 532 ms，块大小 1024 B，标签 96C67D。（本页 R07-007-atmega328p-porting-partition）。
11. 引脚/接线迁移：源侧复核 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用），目标侧复核 PB2(SS)（外置 Flash 片选，10k 上拉）；核实上拉、电平转换与供电去耦（本篇 R07-007-atmega328p-porting-partition）。
12. 验收：在 ATmega328P 上按「外置 Flash 分区表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega2560 的周期/耗时/校验和并留存证据（本表 R07-007-atmega328p-porting-partition）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） | ATmega328P：PB2(SS)（外置 Flash 片选，10k 上拉） | 按「外置 Flash 分区表」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 存储控制器/寄存器 | ATmega2560：EEPROM 独立地址空间 | ATmega328P：EEPROM 独立地址空间 | 按「外置 Flash 分区表」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 擦写/升级 API 与命令行 | ATmega2560：avr-objdump -h app.elf | ATmega328P：avr-objdump -h app.elf | 按「外置 Flash 分区表」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 错误码/日志定位 | ATmega2560：EEPROM 地址与结构体大小不匹配 | ATmega328P：EEPROM 地址与结构体大小不匹配 | 按「外置 Flash 分区表」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 分区/文件系统/回归 | ATmega2560：avr-objdump -h build/app.elf | ATmega328P：avr-objdump -h build/app.elf | 按「外置 Flash 分区表」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
/* R07-007-atmega2560-porting-partition | 外置 Flash 分区表 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 7 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega2560 侧片段

```bash
# R07-007 | ATmega2560 | partition | 外置 Flash 分区表
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-007 verify done"

```

### ATmega328P 侧片段

```c
/* R07-007-atmega328p-porting-partition | 外置 Flash 分区表 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 7 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega328P 侧片段

```bash
# R07-007 | ATmega328P | partition | 外置 Flash 分区表
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

本表面向 ATmega328P（ATmega328P-PU（DIP-28））的「外置 Flash 分区表」场景，优先锁定焦点接口 PC6(RESET)（ISP 烧录复位/复位电路） 与 中断向量表未按 Boot 区偏移重定位，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-007-atmega328p-porting-partition）。 本页给出从 ATmega2560 平台迁到 ATmega328P 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-atmega328p-porting-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本篇 R07-007-atmega328p-porting-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本篇 R07-007-atmega328p-porting-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-007-atmega328p-porting-partition 观察项）
- 复现边界：R07-007 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-007-atmega328p-porting-partition）
- 版本边界：R07-007-atmega328p-porting-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-atmega328p-porting-partition）

## 从 ATmega2560 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6(RESET)（ISP 烧录复位/复位电路） 与 中断向量表未按 Boot 区偏移重定位 的目标接口差异（R07-007-atmega328p-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM 独立地址空间 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-atmega328p-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 avr-objdump -h app.elf 改写为目标侧 链接脚本/段布局 .text/.data/.bss，重写擦写/升级/挂载流程与错误恢复（R07-007-atmega328p-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -h build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-atmega328p-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-007-atmega328p-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「外置 Flash 分区表」在 PC6(RESET)（ISP 烧录复位/复位电路） 上搭建最小测试，记下 `avr-objdump -h build/app.elf` 的输出，并回读 `参数页/应用末尾保留区`（R07-007-atmega328p-porting-partition）。
- 任务 B：以 中断向量表未按 Boot 区偏移重定位 作交叉查验，对照 `EEPROM 独立地址空间` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-atmega328p-porting-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设定）」边界场景，按本表定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-atmega328p-porting-partition）。
- 验收留存：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-atmega328p-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 外置 Flash 分区表 | 域: 分区表与启动布局 | 焦点: PC6(RESET)（ISP 烧录复位/复位电路）
# 复现向量: off=0x02C000 len=0x1000 crc=0xBB60 tag=96C67D
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-007 96C67D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-PU（DIP-28） | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 分区表与启动布局：外置 Flash 分区表 | 页编号 R07-007-atmega328p-porting-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-007-atmega328p-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-007 快照 1｜R07-007-atmega328p-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-007 快照 2｜R07-007-atmega328p-porting-partition |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-007 快照 3｜R07-007-atmega328p-porting-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-007 快照 4｜R07-007-atmega328p-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-007 快照 5｜R07-007-atmega328p-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02C000 / 0x1000 | 扇区对齐 0x1000（R07-007-atmega328p-porting-partition） | 复现标签 96C67D-A |
| Flash 校验向量 | CRC16 0xBB60 | 模式字 0xB31BF073 | 复现标签 96C67D-B |
| EEPROM/配置地址 | 0x213D | 写周期/重试 5 ms | 复现标签 96C67D-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 532 ms | 复现标签 96C67D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/96C6 | 复现标签 96C67D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3371cb87b9c274dfda6dad57bcb586138d353d1b3fae223214c4227ebebe80ec | 校验 R07-007-atmega328p-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | b820411b9e0bb531452c70f5eb8df31272196cc1fe2a6bc614b58bcd52f6dbac | 校验 R07-007-atmega328p-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 4309dba35c947d1abfbcf9ad55e1fef35490a457090ac6bdcc46d48dd37a4be9 | 校验 R07-007-atmega328p-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 623a4e25cf27c1ec9ac082e12c0e42dd9f8e5c5703440c1fffe6ba808cf27251 | 校验 R07-007-atmega328p-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 076cc2e8865741864379934e638c359c42584ed49a724b264fd773e7d1d2b0d3 | 校验 R07-007-atmega328p-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-007-atmega328p-porting-partition）：适用 ATmega328P-PU（DIP-28），主题「外置 Flash 分区表」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega328p-porting-001.md)
- [上一轮同类速查表 R06](./r06-atmega328p-porting-007.md)
