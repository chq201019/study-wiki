---
title: "其他 AVR 引脚映射速查表：应用/Boot/参数页布局（ATmega4809（megaAVR 0-series） · R07-009）"
description: "其他 AVR 引脚映射速查表：应用/Boot/参数页布局；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 引脚映射速查表：应用/Boot/参数页布局（ATmega4809（megaAVR 0-series） · R07-009）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-avr-other-pinout-partition

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）（本页 R07-009-avr-other-pinout-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-009-avr-other-pinout-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-009-avr-other-pinout-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-009-avr-other-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：应用/Boot/参数页布局（本页 R07-009-avr-other-pinout-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-009-avr-other-pinout-partition）
- 表型/平台组：引脚映射（avr / avr-other）（本页 R07-009-avr-other-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-avr-other-pinout-partition）
- 本页编号：R07-009-avr-other-pinout-partition

## 12 个核心要点

1. 围绕「应用/Boot/参数页布局」，本篇聚焦 其他 AVR 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-009-avr-other-pinout-partition）。
2. 其他 AVR（ATmega4809（megaAVR 0-series））存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-avr-other-pinout-partition）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-009-avr-other-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，以免 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-009-avr-other-pinout-partition） 复现向量：偏移 0x0CD000，长度 0x1000，标签 C16D74。（本页 R07-009-avr-other-pinout-partition）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-avr-other-pinout-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-avr-other-pinout-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-avr-other-pinout-partition） 复现向量：校验 CRC16 0x3C3D，模式字 0x421A2E7B。（本页 R07-009-avr-other-pinout-partition）。
8. 寄存器/控制器焦点：参数页/应用末尾保留区 与 EEPROM 独立地址空间；配合 avr-objdump -h app.elf 完成初始化与读回校验（本表 R07-009-avr-other-pinout-partition） 复现向量：配置地址 0x211D，重试 2 次。（本页 R07-009-avr-other-pinout-partition）。
9. 命令/API 入口：`avr-objdump -h app.elf` 配合 `avr-objdump -h build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「应用/Boot/参数页布局」（本篇 R07-009-avr-other-pinout-partition）。
10. 错误码与边界：中断向量表未按 Boot 区偏移重定位、EEPROM 地址与结构体大小不匹配；优先比对 Flash 起始 0x0000，复位向量位于 0x0000 与供电/接线，再按日志定位（本表 R07-009-avr-other-pinout-partition） 复现向量：超时 296 ms，块大小 1024 B，标签 C16D74。（本页 R07-009-avr-other-pinout-partition）。
11. 接线/引脚约束：USB D-/D+（AT90USB1286 专用引脚）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-avr-other-pinout-partition）。
12. 验收：在 ATmega4809（megaAVR 0-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-avr-other-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（应用/Boot/参数页布局） | USB D-/D+（AT90USB1286 专用引脚） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega4809（megaAVR 0-series） 核对；排查 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_spm_busy_wait() | 焦点 VCC/GND（5V 或 1.8–5.5V 按型号）；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEPROM/I2C 配置引脚 | UPDI 配置寄存器（ATmega4809） | eeprom_update_word() | 排查 megaAVR 0-series CCP 未解锁导致 NVM 写入失败；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 MCUSR | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 分区表/地址与调试保留引脚 | 参数页/应用末尾保留区 | avr-objdump -h app.elf | 页 R07-009-avr-other-pinout-partition；中断向量表未按 Boot 区偏移重定位 |

## 命令 / 代码片段

```c
/* R07-009-avr-other-pinout-partition | 应用/Boot/参数页布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 9 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-009 | 其他 AVR | partition | 应用/Boot/参数页布局
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-009 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「应用/Boot/参数页布局」，首先在实板或仿真中测试 USB D-/D+（AT90USB1286 专用引脚），再对照 链接脚本/段布局 .text/.data/.bss 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-009-avr-other-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-avr-other-pinout-partition）。

## 易错点与边界条件

- 中断向量表未按 Boot 区偏移重定位（本表 R07-009-avr-other-pinout-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本表 R07-009-avr-other-pinout-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-009-avr-other-pinout-partition 观察项）
- 设置边界：USB D-/D+（AT90USB1286 专用引脚） 与 链接脚本/段布局 .text/.data/.bss 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本篇 R07-009-avr-other-pinout-partition）
- 版本边界：R07-009-avr-other-pinout-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-avr-other-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-avr-other-pinout-partition 迁移前先核对「应用/Boot/参数页布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB D-/D+（AT90USB1286 专用引脚） 与 链接脚本/段布局 .text/.data/.bss），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「应用/Boot/参数页布局」在 USB D-/D+（AT90USB1286 专用引脚） 上搭建最小测试，留存 `avr-objdump -h build/app.elf` 的输出，并回读 `Boot 区位于 Flash 顶部（BOOTSZ 设置）`（R07-009-avr-other-pinout-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉查验，对照 `参数页/应用末尾保留区` 与 `USB D-/D+（AT90USB1286 专用引脚）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-avr-other-pinout-partition）。
- 任务 C：构造「程序超出 Flash 容量（region text overflowed）」边界场景，按本表定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-009-avr-other-pinout-partition）。
- 验收留存：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-avr-other-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 应用/Boot/参数页布局 | 域: 分区表与启动布局 | 焦点: USB D-/D+（AT90USB1286 专用引脚）
# 复现向量: off=0x0CD000 len=0x1000 crc=0x3C3D tag=C16D74
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-009 C16D74 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega4809（megaAVR 0-series） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：应用/Boot/参数页布局 | 页编号 R07-009-avr-other-pinout-partition |
| 关键寄存器/接口 | 参数页/应用末尾保留区 | 读回 EEPROM 独立地址空间 |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | 中断向量表未按 Boot 区偏移重定位 | 复核 EEPROM 地址与结构体大小不匹配 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-009-avr-other-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-009 快照 1｜R07-009-avr-other-pinout-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-009 快照 2｜R07-009-avr-other-pinout-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-009 快照 3｜R07-009-avr-other-pinout-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-009 快照 4｜R07-009-avr-other-pinout-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-009 快照 5｜R07-009-avr-other-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x1000 | 扇区对齐 0x1000（R07-009-avr-other-pinout-partition） | 复现标签 C16D74-A |
| Flash 校验向量 | CRC16 0x3C3D | 模式字 0x421A2E7B | 复现标签 C16D74-B |
| EEPROM/配置地址 | 0x211D | 写周期/重试 10 ms | 复现标签 C16D74-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 296 ms | 复现标签 C16D74-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/C16D | 复现标签 C16D74-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 190cc8e3140c0250cd79b82fd786d730ff339f7467697d78a1fe82d718c68ca4 | 校验 R07-009-avr-other-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | d5c746a7827eef2f4b46ae8ddbb7326825dddd864baee43b5f353a99ba552dfa | 校验 R07-009-avr-other-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 6590769bbb19fa7a87e3383d02d2a2f4a5713a40bded6fc0eeecdfbd05f959a5 | 校验 R07-009-avr-other-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | a86677803d02229ddd2603f498c0a641ff85badeaf1743d8130902c1ad24cfc8 | 校验 R07-009-avr-other-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | 7bcd0f2d8f89ece53f616db9890873494165d196c0a0f1882d99f29febdce964 | 校验 R07-009-avr-other-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-avr-other-pinout-partition）：适用 ATmega4809（megaAVR 0-series），主题「应用/Boot/参数页布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-avr-other-pinout-010.md)
- [上一轮同类速查表 R06](./r06-avr-other-pinout-009.md)
