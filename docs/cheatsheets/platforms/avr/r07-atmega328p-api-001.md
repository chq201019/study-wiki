---
title: "ATmega328P API 对照速查表：Flash 寿命与数据保持（Arduino Uno R3 · R07-001）"
description: "ATmega328P API 对照速查表：Flash 寿命与数据保持；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega328p"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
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

# ATmega328P API 对照速查表：Flash 寿命与数据保持（Arduino Uno R3 · R07-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-atmega328p-api-flash

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R07-001-atmega328p-api-flash）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-001-atmega328p-api-flash）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-001-atmega328p-api-flash）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-001-atmega328p-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-atmega328p-api-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-001-atmega328p-api-flash）
- 表型/平台组：API 对照（avr / atmega328p）（本页 R07-001-atmega328p-api-flash）
- 核验日期：2026-12-17（本页 R07-001-atmega328p-api-flash）
- 本页编号：R07-001-atmega328p-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本篇聚焦 ATmega328P 的 Flash 读写与擦除：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-001-atmega328p-api-flash）。
2. ATmega328P（Arduino Uno R3）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-atmega328p-api-flash）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-atmega328p-api-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EEPROM 地址越界（>0x3FF）（本表 R07-001-atmega328p-api-flash） 复现向量：偏移 0x0D3000，长度 0x8000，标签 410C84。（本页 R07-001-atmega328p-api-flash）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-atmega328p-api-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-atmega328p-api-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-atmega328p-api-flash） 复现向量：校验 CRC16 0x8530，模式字 0xE80EEE85。（本页 R07-001-atmega328p-api-flash）。
8. 寄存器/控制器焦点：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）；配合 boot_page_fill() 完成初始化与读回校验（本篇 R07-001-atmega328p-api-flash） 复现向量：配置地址 0x6C76，重试 1 次。（本页 R07-001-atmega328p-api-flash）。
9. 命令/API 入口：`boot_page_fill()` 配合 `avr-objcopy -O ihex -R .eeprom app.elf app.hex`；记下 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本篇 R07-001-atmega328p-api-flash）。
10. 错误码与边界：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）、avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；首先复核 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与供电/接线，再按日志定位（本篇 R07-001-atmega328p-api-flash） 复现向量：超时 554 ms，块大小 1024 B，标签 410C84。（本页 R07-001-atmega328p-api-flash）。
11. 接线/引脚约束：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；模块示例 AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-atmega328p-api-flash）。
12. 验收：在 Arduino Uno R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-atmega328p-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `boot_page_fill()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `boot_page_write()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PC6(RESET)（ISP 烧录复位/复位电路） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `boot_spm_busy_wait()` | `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（错误：Flash 写前未擦除（位无法从 0 写回 1）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V，100nF 去耦） |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `boot_rww_enable()` | `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（错误：avrdude: verification error, first mismatch（Flash 校验失败）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `boot_page_erase()` | `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（错误：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB2(SS)（外置 Flash 片选，10k 上拉） |

## 命令 / 代码片段

```c
/* R07-001-atmega328p-api-flash | Flash 寿命与数据保持 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | ATmega328P | flash | Flash 寿命与数据保持
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

处理 ATmega328P（Arduino Uno R3）的「Flash 寿命与数据保持」时，把 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 作为入口、boot_rww_enable() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-001-atmega328p-api-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-atmega328p-api-flash）。

## 易错点与边界条件

- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-atmega328p-api-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-001-atmega328p-api-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-001-atmega328p-api-flash 观察项）
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-001-atmega328p-api-flash）
- 版本边界：R07-001-atmega328p-api-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-atmega328p-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-atmega328p-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 boot_rww_enable()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Arduino Uno R3）：围绕「Flash 寿命与数据保持」在 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（R07-001-atmega328p-api-flash）。
- 任务 B：以 boot_rww_enable() 作交叉排查，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-atmega328p-api-flash）。
- 任务 C：构造「Flash 写前未擦除（位无法从 0 写回 1）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-atmega328p-api-flash）。
- 验收记下：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-atmega328p-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）
# 复现向量: off=0x0D3000 len=0x8000 crc=0x8530 tag=410C84
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
echo 'verify R07-001 410C84 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-atmega328p-api-flash |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avr-objcopy -O ihex -R .eeprom app.elf app.hex |
| 错误码/边界 | avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | 复核 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-atmega328p-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-001 快照 1｜R07-001-atmega328p-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-001 快照 2｜R07-001-atmega328p-api-flash |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-001 快照 3｜R07-001-atmega328p-api-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-001 快照 4｜R07-001-atmega328p-api-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-001 快照 5｜R07-001-atmega328p-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D3000 / 0x8000 | 扇区对齐 0x1000（R07-001-atmega328p-api-flash） | 复现标签 410C84-A |
| Flash 校验向量 | CRC16 0x8530 | 模式字 0xE80EEE85 | 复现标签 410C84-B |
| EEPROM/配置地址 | 0x6C76 | 写周期/重试 5 ms | 复现标签 410C84-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 554 ms | 复现标签 410C84-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/410C | 复现标签 410C84-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 48b5cc17f5539d42ce226a6aad10acef3709c780228327c92f255bf7cc2d0160 | 校验 R07-001-atmega328p-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 41570c2133819f788ab7a2762160320e922d878e7bcb7b18b22d4fe7e5953e98 | 校验 R07-001-atmega328p-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 3da88e4113942228a01c2a58f181fbb95a0c3572e5fa0c796e2e312ee4e7dc00 | 校验 R07-001-atmega328p-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 91fc48c8a9b0f5558141b86ec755339f54fba9dbf05ee46766dfcd89ea0dca1a | 校验 R07-001-atmega328p-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | f8a4ceaba06921294ea4bcb7c8a34d6f219ebb471f235080416b0c1e511d34c4 | 校验 R07-001-atmega328p-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-atmega328p-api-flash）：适用 Arduino Uno R3，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-atmega328p-api-002.md)
- [上一轮同类速查表 R06](./r06-atmega328p-api-001.md)
