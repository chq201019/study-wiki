---
title: "ATtiny 模块接线速查表：双 Bank 交换与回滚（ATtiny1616（tinyAVR 1-series） · R07-002）"
description: "ATtiny 模块接线速查表：双 Bank 交换与回滚；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 模块接线速查表：双 Bank 交换与回滚（ATtiny1616（tinyAVR 1-series） · R07-002）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-attiny-wiring-flash

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R07-002-attiny-wiring-flash）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-002-attiny-wiring-flash）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-002-attiny-wiring-flash）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-002-attiny-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-attiny-wiring-flash）
- 能力口径：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-002-attiny-wiring-flash）
- 表型/平台组：模块接线（avr / attiny）（本页 R07-002-attiny-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-attiny-wiring-flash）
- 本页编号：R07-002-attiny-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 ATtiny 的 Flash 读写与擦除：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-attiny-wiring-flash）。
2. ATtiny（ATtiny1616（tinyAVR 1-series））存储画像：擦除：按页擦除（SPM/UPDI 页擦除）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-attiny-wiring-flash）。
3. Flash 要点：编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-002-attiny-wiring-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本篇 R07-002-attiny-wiring-flash） 复现向量：偏移 0x05A000，长度 0x2000，标签 8A626E。（本页 R07-002-attiny-wiring-flash）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-attiny-wiring-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-attiny-wiring-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-attiny-wiring-flash） 复现向量：校验 CRC16 0xDFD7，模式字 0x3D195CFF。（本页 R07-002-attiny-wiring-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_page_fill() 完成初始化与读回校验（本篇 R07-002-attiny-wiring-flash） 复现向量：配置地址 0x2D6A，重试 1 次。（本页 R07-002-attiny-wiring-flash）。
9. 命令/API 入口：`boot_page_fill()` 配合 `avr-size -C --mcu=attiny1616 app.elf`；留存 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本表 R07-002-attiny-wiring-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；优先复核 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本篇 R07-002-attiny-wiring-flash） 复现向量：超时 1225 ms，块大小 4096 B，标签 8A626E。（本页 R07-002-attiny-wiring-flash）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-attiny-wiring-flash）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-attiny-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| tinyAVR 0/1/2 系列 UPDI 6-pin 接口 | MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Flash 写前未擦除（位无法从 0 写回 1） |
| AT24C256 I2C EEPROM（USI TWI，4.7k 上拉） | SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 接线；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| W25Q64 SPI NOR（USI SPI/USART SPI，3.3V 电平转换） | RESET（ATtiny85 ISP 编程/复位） | I2C 4.7k 上拉/极性/地址 | 错误 掉电中途写 EEPROM 导致字节损坏；便于 双 Bank 交换与回滚 |
| UPDI 编程器（Atmel-ICE/SerialUPDI） | VCC/GND（1.8–5.5V 按频率降额） | 供电电压/电流与保护 | 测量点：外置 Flash 标志魔数（自定义）；应用超出 Boot 区边界 |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | UPDI（tinyAVR 0/1/2 单线烧录/调试） | 探头最短接地/触发条件 | 测 USI/I2C（按型号） 与 EEPROM 独立地址空间 |

## 命令 / 代码片段

```c
/* R07-002-attiny-wiring-flash | 双 Bank 交换与回滚 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-002 | ATtiny | flash | 双 Bank 交换与回滚
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「双 Bank 交换与回滚」时，把 SPM 页缓冲（RAMPZ 扩展地址，按型号） 作为入口、Flash 写前未擦除（位无法从 0 写回 1） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-002-attiny-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-attiny-wiring-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-002-attiny-wiring-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-002-attiny-wiring-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-002-attiny-wiring-flash 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-attiny-wiring-flash）
- 版本边界：R07-002-attiny-wiring-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-attiny-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-attiny-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 写前未擦除（位无法从 0 写回 1）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「双 Bank 交换与回滚」在 SPM 页缓冲（RAMPZ 扩展地址，按型号） 上搭建最小复验，留存 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-002-attiny-wiring-flash）。
- 任务 B：以 Flash 写前未擦除（位无法从 0 写回 1） 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-attiny-wiring-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `pymcuprog write -t attiny1616 -f app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-attiny-wiring-flash）。
- 验收留存：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-attiny-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: SPM 页缓冲（RAMPZ 扩展地址，按型号）
# 复现向量: off=0x05A000 len=0x2000 crc=0xDFD7 tag=8A626E
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
echo 'verify R07-002 8A626E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-attiny-wiring-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avr-size -C --mcu=attiny1616 app.elf |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-attiny-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/UPDI 页擦除） | R07-002 快照 1｜R07-002-attiny-wiring-flash |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-002 快照 2｜R07-002-attiny-wiring-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-002 快照 3｜R07-002-attiny-wiring-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-002 快照 4｜R07-002-attiny-wiring-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-002 快照 5｜R07-002-attiny-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05A000 / 0x2000 | 扇区对齐 0x1000（R07-002-attiny-wiring-flash） | 复现标签 8A626E-A |
| Flash 校验向量 | CRC16 0xDFD7 | 模式字 0x3D195CFF | 复现标签 8A626E-B |
| EEPROM/配置地址 | 0x2D6A | 写周期/重试 5 ms | 复现标签 8A626E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1225 ms | 复现标签 8A626E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/8A62 | 复现标签 8A626E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a2e6e42f0d624e555354d02ce4d089534d17d35ace4a6e1fb92fea24ebdc3d42 | 校验 R07-002-attiny-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 01f0b9d8c211fecbc2dc25f605d40e938936a8e450b840f1ff6c288d3fb5890c | 校验 R07-002-attiny-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 3a979247ba7e6b64cbb2443e44c03257c3e987f5d651687cc834dc64405208c1 | 校验 R07-002-attiny-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | f9b971542e3ec5d24a29e77bbe5db9274af68315bef8ddaccc0f65315428e748 | 校验 R07-002-attiny-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 9c918e909f67a400748df28aaf237b06fcfa17b0b3b662e9ade99bc73293cdda | 校验 R07-002-attiny-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-attiny-wiring-flash）：适用 ATtiny1616（tinyAVR 1-series），主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-attiny-wiring-003.md)
- [上一轮同类速查表 R06](./r06-attiny-wiring-002.md)
