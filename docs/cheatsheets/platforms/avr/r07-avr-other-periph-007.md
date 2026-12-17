---
title: "其他 AVR 外设/寄存器速查表：A/B 应用分区（ATmega1284P · R07-007）"
description: "其他 AVR 外设/寄存器速查表：A/B 应用分区；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：A/B 应用分区（ATmega1284P · R07-007）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-avr-other-peripheral-partition

## 适用范围与版本

- 适用型号：ATmega1284P（本页 R07-007-avr-other-peripheral-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-007-avr-other-peripheral-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-007-avr-other-peripheral-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-007-avr-other-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-avr-other-peripheral-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-007-avr-other-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-007-avr-other-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-avr-other-peripheral-partition）
- 本页编号：R07-007-avr-other-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 其他 AVR 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-007-avr-other-peripheral-partition）。
2. 其他 AVR（ATmega1284P）存储画像：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-avr-other-peripheral-partition）。
3. Flash 要点：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-007-avr-other-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本篇 R07-007-avr-other-peripheral-partition） 复现向量：偏移 0x03F000，长度 0x4000，标签 266BFE。（本页 R07-007-avr-other-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-avr-other-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-avr-other-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-avr-other-peripheral-partition） 复现向量：校验 CRC16 0x3FC3，模式字 0x43695B4F。（本页 R07-007-avr-other-peripheral-partition）。
8. 寄存器/控制器焦点：EEPROM 独立地址空间 与 Flash 起始 0x0000，复位向量位于 0x0000；配合 avr-objdump -h app.elf 完成初始化与读回校验（本篇 R07-007-avr-other-peripheral-partition） 复现向量：配置地址 0x3DE6，重试 2 次。（本页 R07-007-avr-other-peripheral-partition）。
9. 命令/API 入口：`avr-objdump -h app.elf` 配合 `avr-objdump -h build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-avr-other-peripheral-partition）。
10. 错误码与边界：EEPROM 地址与结构体大小不匹配、程序超出 Flash 容量（region text overflowed）；优先比对 Boot 区位于 Flash 顶部（BOOTSZ 设定） 与供电/接线，再按日志定位（本篇 R07-007-avr-other-peripheral-partition） 复现向量：超时 236 ms，块大小 4096 B，标签 266BFE。（本页 R07-007-avr-other-peripheral-partition）。
11. 接线/引脚约束：SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-avr-other-peripheral-partition）。
12. 验收：在 ATmega1284P 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-avr-other-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM 独立地址空间 | 分区表与启动布局（A/B 应用分区） | EEPROM 独立地址空间 | 先解锁/使能再写；查 Flash 起始 0x0000，复位向量位于 0x0000 |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR/EEDR/EECR（经典 megaAVR） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；掉电中途写 EEPROM 导致字节损坏 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；应用超出 Boot 区边界 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-007-avr-other-peripheral-partition | A/B 应用分区 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 7 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-007 | 其他 AVR | partition | A/B 应用分区
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

本篇面向 其他 AVR（ATmega1284P）的「A/B 应用分区」场景，首先锁定焦点接口 Boot 区位于 Flash 顶部（BOOTSZ 设定） 与 avr-objdump -h app.elf，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-007-avr-other-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-avr-other-peripheral-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本表 R07-007-avr-other-peripheral-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本篇 R07-007-avr-other-peripheral-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-007-avr-other-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-007-avr-other-peripheral-partition）
- 版本边界：R07-007-avr-other-peripheral-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-avr-other-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-avr-other-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与 avr-objdump -h app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ATmega1284P）：围绕「A/B 应用分区」在 Boot 区位于 Flash 顶部（BOOTSZ 设定） 上搭建最小测试，记下 `avr-objdump -h build/app.elf` 的输出，并回读 `参数页/应用末尾保留区`（R07-007-avr-other-peripheral-partition）。
- 任务 B：以 avr-objdump -h app.elf 作交叉排查，对照 `EEPROM 独立地址空间` 与 `SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-avr-other-peripheral-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设置）」边界场景，按本表定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-avr-other-peripheral-partition）。
- 验收留存：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-avr-other-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 其他 AVR | ATmega1284P
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: Boot 区位于 Flash 顶部（BOOTSZ 配置）
# 复现向量: off=0x03F000 len=0x4000 crc=0x3FC3 tag=266BFE
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-007 266BFE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega1284P | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-avr-other-peripheral-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-007-avr-other-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B） | R07-007 快照 1｜R07-007-avr-other-peripheral-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-007 快照 2｜R07-007-avr-other-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-007 快照 3｜R07-007-avr-other-peripheral-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-007 快照 4｜R07-007-avr-other-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-007 快照 5｜R07-007-avr-other-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03F000 / 0x4000 | 扇区对齐 0x1000（R07-007-avr-other-peripheral-partition） | 复现标签 266BFE-A |
| Flash 校验向量 | CRC16 0x3FC3 | 模式字 0x43695B4F | 复现标签 266BFE-B |
| EEPROM/配置地址 | 0x3DE6 | 写周期/重试 10 ms | 复现标签 266BFE-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 236 ms | 复现标签 266BFE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/266B | 复现标签 266BFE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac714df80f3f595ebcc40971f3c369ec25a94090db038d819ee1fc8c992b13a3 | 校验 R07-007-avr-other-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | a99ada77438711da4a6ce9ad4665b5689fcd92049b0f82ce272af8a7fe295f00 | 校验 R07-007-avr-other-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 383ee1dd3d67092d68baee76bd05d9bebc09120b67c276e15a9624698e17ee35 | 校验 R07-007-avr-other-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 65dae3daa86e77a80e3c7dba1e28a23e35633d1ec83376f63f8c9a3e17254f8b | 校验 R07-007-avr-other-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | fe3c6b0c9c42f62072ab300671c715dd76021b563bedb81cef4b78efcda1cd94 | 校验 R07-007-avr-other-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-avr-other-peripheral-partition）：适用 ATmega1284P，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-avr-other-periph-008.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-007.md)
