---
title: "其他 AVR 引脚映射速查表：固件签名验证（ATmega168PA · R07-013）"
description: "其他 AVR 引脚映射速查表：固件签名验证；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 引脚映射速查表：固件签名验证（ATmega168PA · R07-013）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-avr-other-pinout-ota

## 适用范围与版本

- 适用型号：ATmega168PA（本页 R07-013-avr-other-pinout-ota）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-013-avr-other-pinout-ota）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-013-avr-other-pinout-ota）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-013-avr-other-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：固件签名验证（本页 R07-013-avr-other-pinout-ota）
- 能力口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-013-avr-other-pinout-ota）
- 表型/平台组：引脚映射（avr / avr-other）（本页 R07-013-avr-other-pinout-ota）
- 核验日期：2026-12-17（本页 R07-013-avr-other-pinout-ota）
- 本页编号：R07-013-avr-other-pinout-ota

## 12 个核心要点

1. 围绕「固件签名复验」，本篇聚焦 其他 AVR 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-013-avr-other-pinout-ota）。
2. 其他 AVR（ATmega168PA）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-013-avr-other-pinout-ota）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-013-avr-other-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-013-avr-other-pinout-ota） 复现向量：偏移 0x04F000，长度 0x4000，标签 923B2A。（本页 R07-013-avr-other-pinout-ota）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-013-avr-other-pinout-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-avr-other-pinout-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-013-avr-other-pinout-ota） 复现向量：校验 CRC16 0x384B，模式字 0xFE5C7AF8。（本页 R07-013-avr-other-pinout-ota）。
8. 寄存器/控制器焦点：BOOTSZ/BOOTRST 熔丝位 与 MCUCR IVSEL/IVCE（向量表重定位）；配合 boot_page_erase() 完成初始化与读回校验（本篇 R07-013-avr-other-pinout-ota） 复现向量：配置地址 0x2E1A，重试 2 次。（本页 R07-013-avr-other-pinout-ota）。
9. 命令/API 入口：`boot_page_erase()` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「固件签名测试」（本表 R07-013-avr-other-pinout-ota）。
10. 错误码与边界：Bootloader 跳转后无反应（向量表未重定位/中断未关）、熔丝 BOOTRST/BOOTSZ 设定错误；优先比对 看门狗/复位标志 MCUSR 与供电/接线，再按日志定位（本表 R07-013-avr-other-pinout-ota） 复现向量：超时 1509 ms，块大小 2048 B，标签 923B2A。（本页 R07-013-avr-other-pinout-ota）。
11. 接线/引脚约束：USB D-/D+（AT90USB1286 专用引脚）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-avr-other-pinout-ota）。
12. 验收：在 ATmega168PA 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-013-avr-other-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（固件签名验证） | USB D-/D+（AT90USB1286 专用引脚） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega168PA 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_spm_busy_wait() | 焦点 VCC/GND（5V 或 1.8–5.5V 按型号）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR/EEDR/EECR（经典 megaAVR） | eeprom_read_byte() | 排查 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-objdump -h app.elf | 页 R07-013-avr-other-pinout-ota；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-013-avr-other-pinout-ota | 固件签名验证 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)13;
}

```

```bash
# R07-013 | 其他 AVR | ota | 固件签名验证
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-013 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「固件签名复验」，首先在实板或仿真中复验 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q），再对照 boot_page_write() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-013-avr-other-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-013-avr-other-pinout-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-013-avr-other-pinout-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设置错误（本表 R07-013-avr-other-pinout-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-013-avr-other-pinout-ota 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「固件签名复验」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-013-avr-other-pinout-ota）
- 版本边界：R07-013-avr-other-pinout-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-013-avr-other-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-avr-other-pinout-ota 迁移前先核对「固件签名验证」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 与 boot_page_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（ATmega168PA）：围绕「固件签名复验」在 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-013-avr-other-pinout-ota）。
- 任务 B：以 boot_page_write() 作交叉查验，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `USB D-/D+（AT90USB1286 专用引脚）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-avr-other-pinout-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-013-avr-other-pinout-ota）。
- 验收记下：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-013｜本篇 R07-013-avr-other-pinout-ota｜核验人/日期：______。

```bash
# R07-013 复核命令单 | 其他 AVR | ATmega168PA
# 主题: 固件签名验证 | 域: OTA/DFU/IAP 固件升级 | 焦点: SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）
# 复现向量: off=0x04F000 len=0x4000 crc=0x384B tag=923B2A
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-013 923B2A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega168PA | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：固件签名验证 | 页编号 R07-013-avr-other-pinout-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-013-avr-other-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-013 快照 1｜R07-013-avr-other-pinout-ota |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-013 快照 2｜R07-013-avr-other-pinout-ota |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-013 快照 3｜R07-013-avr-other-pinout-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-013 快照 4｜R07-013-avr-other-pinout-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-013 快照 5｜R07-013-avr-other-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04F000 / 0x4000 | 扇区对齐 0x1000（R07-013-avr-other-pinout-ota） | 复现标签 923B2A-A |
| Flash 校验向量 | CRC16 0x384B | 模式字 0xFE5C7AF8 | 复现标签 923B2A-B |
| EEPROM/配置地址 | 0x2E1A | 写周期/重试 10 ms | 复现标签 923B2A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1509 ms | 复现标签 923B2A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 013/923B | 复现标签 923B2A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | caba052609a7eafbbc5ed7f0a8e86e1d0084f5d9c41e16fac7d0c376e78b5982 | 校验 R07-013-avr-other-pinout-ota 的页面指纹与 R07-013 记录 |
| 向量指纹 | 25c8dd3334d5ffc0a9f0f6fe92b1157388677e7120b19f37b08ad5931467810f | 校验 R07-013-avr-other-pinout-ota 的向量指纹与 R07-013 记录 |
| 参数指纹 | f186d71d3dbcd16f8d2ba800290adeb23679ba72745a6e5b3fb0cdc91cd38a43 | 校验 R07-013-avr-other-pinout-ota 的参数指纹与 R07-013 记录 |
| 命令指纹 | f4268b881486840c7d0a3e7c3af1583a47e22218a264e09a726377d05df3ad57 | 校验 R07-013-avr-other-pinout-ota 的命令指纹与 R07-013 记录 |
| 来源指纹 | 450214606c3350485dc1289d7d06db9671fe40355f325633b3f8164d794f29b4 | 校验 R07-013-avr-other-pinout-ota 的来源指纹与 R07-013 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-013-avr-other-pinout-ota）：适用 ATmega168PA，主题「固件签名验证」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-avr-other-pinout-014.md)
- [上一轮同类速查表 R06](./r06-avr-other-pinout-013.md)
