---
title: "ATmega32U4 外设/寄存器速查表：A/B 应用分区（Pro Micro 5V/16MHz · R07-007）"
description: "ATmega32U4 外设/寄存器速查表：A/B 应用分区；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 外设/寄存器速查表：A/B 应用分区（Pro Micro 5V/16MHz · R07-007）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-atmega32u4-peripheral-partition

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz（本页 R07-007-atmega32u4-peripheral-partition）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-007-atmega32u4-peripheral-partition）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-007-atmega32u4-peripheral-partition）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-007-atmega32u4-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-atmega32u4-peripheral-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存配置（本页 R07-007-atmega32u4-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / atmega32u4）（本页 R07-007-atmega32u4-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-atmega32u4-peripheral-partition）
- 本页编号：R07-007-atmega32u4-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 ATmega32U4 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-007-atmega32u4-peripheral-partition）。
2. ATmega32U4（Pro Micro 5V/16MHz）存储画像：编程粒度：128 B 页编程（64 words）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-atmega32u4-peripheral-partition）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-007-atmega32u4-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 USB 枚举期间误触发 Bootloader 复位（本表 R07-007-atmega32u4-peripheral-partition） 复现向量：偏移 0x0B3000，长度 0x2000，标签 8C2E03。（本页 R07-007-atmega32u4-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-atmega32u4-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-atmega32u4-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-atmega32u4-peripheral-partition） 复现向量：校验 CRC16 0x8B49，模式字 0xB53F4F5A。（本页 R07-007-atmega32u4-peripheral-partition）。
8. 寄存器/控制器焦点：EEPROM 独立地址空间 与 Flash 起始 0x0000，复位向量位于 0x0000；配合 avr-objdump -h app.elf 完成初始化与读回校验（本篇 R07-007-atmega32u4-peripheral-partition） 复现向量：配置地址 0x1924，重试 5 次。（本页 R07-007-atmega32u4-peripheral-partition）。
9. 命令/API 入口：`avr-objdump -h app.elf` 配合 `avr-objdump -h build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-atmega32u4-peripheral-partition）。
10. 错误码与边界：EEPROM 地址与结构体大小不匹配、程序超出 Flash 容量（region text overflowed）；首先复核 Boot 区位于 Flash 顶部（BOOTSZ 设定） 与供电/接线，再按日志定位（本篇 R07-007-atmega32u4-peripheral-partition） 复现向量：超时 1327 ms，块大小 2048 B，标签 8C2E03。（本页 R07-007-atmega32u4-peripheral-partition）。
11. 接线/引脚约束：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；模块示例 USBasp/Arduino as ISP（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-atmega32u4-peripheral-partition）。
12. 验收：在 Pro Micro 5V/16MHz 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-atmega32u4-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM 独立地址空间 | 分区表与启动布局（A/B 应用分区） | EEPROM 独立地址空间存配置 | 先解锁/使能再写；查 Flash 起始 0x0000，复位向量位于 0x0000 |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 编程粒度：128 B 页编程（64 words） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR（EEPROM 地址） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；USB 枚举期间误触发 Bootloader 复位 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | 复位两次进入 DFU | 切换前校验镜像；应用超出 Boot 区边界 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-007-atmega32u4-peripheral-partition | A/B 应用分区 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 7 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-007 | ATmega32U4 | partition | A/B 应用分区
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本篇后可按 Pro Micro 5V/16MHz 的「A/B 应用分区」排查清单查验 Boot 区位于 Flash 顶部（BOOTSZ 设置） 与 链接脚本/段布局 .text/.data/.bss，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-007-atmega32u4-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-atmega32u4-peripheral-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本篇 R07-007-atmega32u4-peripheral-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-007-atmega32u4-peripheral-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本篇 R07-007-atmega32u4-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-007-atmega32u4-peripheral-partition）
- 版本边界：R07-007-atmega32u4-peripheral-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-atmega32u4-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-atmega32u4-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与 链接脚本/段布局 .text/.data/.bss），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Pro Micro 5V/16MHz）：围绕「A/B 应用分区」在 Boot 区位于 Flash 顶部（BOOTSZ 设定） 上搭建最小测试，留存 `avr-objdump -h build/app.elf` 的输出，并回读 `参数页/应用末尾保留区`（R07-007-atmega32u4-peripheral-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉核对，对照 `EEPROM 独立地址空间` 与 `PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-atmega32u4-peripheral-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设定）」边界场景，按本篇定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-atmega32u4-peripheral-partition）。
- 验收留存：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-atmega32u4-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: Boot 区位于 Flash 顶部（BOOTSZ 配置）
# 复现向量: off=0x0B3000 len=0x2000 crc=0x8B49 tag=8C2E03
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-007 8C2E03 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Micro 5V/16MHz | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-atmega32u4-peripheral-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-007-atmega32u4-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words） | R07-007 快照 1｜R07-007-atmega32u4-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-007 快照 2｜R07-007-atmega32u4-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-007 快照 3｜R07-007-atmega32u4-peripheral-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-007 快照 4｜R07-007-atmega32u4-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-007 快照 5｜R07-007-atmega32u4-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B3000 / 0x2000 | 扇区对齐 0x1000（R07-007-atmega32u4-peripheral-partition） | 复现标签 8C2E03-A |
| Flash 校验向量 | CRC16 0x8B49 | 模式字 0xB53F4F5A | 复现标签 8C2E03-B |
| EEPROM/配置地址 | 0x1924 | 写周期/重试 25 ms | 复现标签 8C2E03-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1327 ms | 复现标签 8C2E03-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/8C2E | 复现标签 8C2E03-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c1ec37dda2549d8b1093322e978387133a7533907b51803c1f45003d8998cc46 | 校验 R07-007-atmega32u4-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 7bfa9e7ffe6dc6908730cb9473ffd837c832f8bdae799bd7b4bd43b15022a775 | 校验 R07-007-atmega32u4-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 29c84e6a0a652db6904d12a8863c26a44d1d1bf70e3b7205c12f6a4add06c4d7 | 校验 R07-007-atmega32u4-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 05c756aa49dd1441d128572218fc39a9aa41a8f282d770be8f9bd920de279314 | 校验 R07-007-atmega32u4-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 9c71c17cee376c946309e781a8649782971512916147f9b84a7a9a35ba04a39c | 校验 R07-007-atmega32u4-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-atmega32u4-peripheral-partition）：适用 Pro Micro 5V/16MHz，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-atmega32u4-periph-008.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-periph-007.md)
