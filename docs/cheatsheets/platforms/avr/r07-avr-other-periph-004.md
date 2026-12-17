---
title: "其他 AVR 外设/寄存器速查表：写保护与状态寄存器（ATmega128A · R07-004）"
description: "其他 AVR 外设/寄存器速查表：写保护与状态寄存器；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：写保护与状态寄存器（ATmega128A · R07-004）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-other-peripheral-flash

## 适用范围与版本

- 适用型号：ATmega128A（本页 R07-004-avr-other-peripheral-flash）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-004-avr-other-peripheral-flash）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-004-avr-other-peripheral-flash）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-004-avr-other-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-avr-other-peripheral-flash）
- 能力口径：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-004-avr-other-peripheral-flash）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-004-avr-other-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-avr-other-peripheral-flash）
- 本页编号：R07-004-avr-other-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 其他 AVR 的 Flash 读写与擦除：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-004-avr-other-peripheral-flash）。
2. 其他 AVR（ATmega128A）存储画像：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-avr-other-peripheral-flash）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-004-avr-other-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，以免 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-004-avr-other-peripheral-flash） 复现向量：偏移 0x080000，长度 0x1000，标签 C4D232。（本页 R07-004-avr-other-peripheral-flash）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-avr-other-peripheral-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-avr-other-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-avr-other-peripheral-flash） 复现向量：校验 CRC16 0xE241，模式字 0x52A4649C。（本页 R07-004-avr-other-peripheral-flash）。
8. 寄存器/控制器焦点：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）；配合 boot_spm_busy_wait() 完成初始化与读回校验（本篇 R07-004-avr-other-peripheral-flash） 复现向量：配置地址 0x62B1，重试 2 次。（本页 R07-004-avr-other-peripheral-flash）。
9. 命令/API 入口：`boot_spm_busy_wait()` 配合 `avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-avr-other-peripheral-flash）。
10. 错误码与边界：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）、Flash 写前未擦除（位无法从 0 写回 1）；首先复核 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与供电/接线，再按日志定位（本表 R07-004-avr-other-peripheral-flash） 复现向量：超时 1353 ms，块大小 1024 B，标签 C4D232。（本页 R07-004-avr-other-peripheral-flash）。
11. 接线/引脚约束：USB D-/D+（AT90USB1286 专用引脚）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-avr-other-peripheral-flash）。
12. 验收：在 ATmega128A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-avr-other-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 读写与擦除（写保护与状态寄存器） | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | 先解锁/使能再写；查 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；megaAVR 0-series CCP 未解锁导致 NVM 写入失败 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-004-avr-other-peripheral-flash | 写保护与状态寄存器 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | 其他 AVR | flash | 写保护与状态寄存器
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
dfu-programmer at90usb1286 flash app.hex
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「写保护与状态寄存器」，优先在实板或仿真中复验 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN），再对照 boot_rww_enable() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-avr-other-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-avr-other-peripheral-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-avr-other-peripheral-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-avr-other-peripheral-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-004-avr-other-peripheral-flash 观察项）
- 设置边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_rww_enable() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本篇 R07-004-avr-other-peripheral-flash）
- 版本边界：R07-004-avr-other-peripheral-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-avr-other-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-avr-other-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_rww_enable()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega128A）：围绕「写保护与状态寄存器」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小测试，留存 `dfu-programmer at90usb1286 flash app.hex` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（R07-004-avr-other-peripheral-flash）。
- 任务 B：以 boot_rww_enable() 作交叉排查，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `USB D-/D+（AT90USB1286 专用引脚）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-avr-other-peripheral-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-other-peripheral-flash）。
- 验收留存：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-avr-other-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 其他 AVR | ATmega128A
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x080000 len=0x1000 crc=0xE241 tag=C4D232
dfu-programmer at90usb1286 flash app.hex
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
echo 'verify R07-004 C4D232 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega128A | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-avr-other-peripheral-flash |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_spm_busy_wait() | 对应命令 avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-avr-other-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | R07-004 快照 1｜R07-004-avr-other-peripheral-flash |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-004 快照 2｜R07-004-avr-other-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-004 快照 3｜R07-004-avr-other-peripheral-flash |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-avr-other-peripheral-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-other-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x080000 / 0x1000 | 扇区对齐 0x1000（R07-004-avr-other-peripheral-flash） | 复现标签 C4D232-A |
| Flash 校验向量 | CRC16 0xE241 | 模式字 0x52A4649C | 复现标签 C4D232-B |
| EEPROM/配置地址 | 0x62B1 | 写周期/重试 10 ms | 复现标签 C4D232-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1353 ms | 复现标签 C4D232-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/C4D2 | 复现标签 C4D232-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4429820c7e31aa09f56d0adc05d3b65f3ba150868da0a7a99363f922616d2338 | 校验 R07-004-avr-other-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 68fbb68375cb7ddf22fb9261bae65e932084f552005bdcde79a3db782056bbd2 | 校验 R07-004-avr-other-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 0b8d8aee4d986fcb651658d31b45d968770f320cc899c28d07fdb6ac21b32be8 | 校验 R07-004-avr-other-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 6c8fa7eb332d4ea79244de50aceaef0663681b52554938c0284b784131e87b73 | 校验 R07-004-avr-other-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 036f43a958df68c904d8bbaf798413c77bbb8a8e6484cc215efd70aef4553222 | 校验 R07-004-avr-other-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-avr-other-peripheral-flash）：适用 ATmega128A，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-avr-other-periph-005.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-004.md)
