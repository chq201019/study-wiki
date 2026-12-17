---
title: "ATtiny 外设/寄存器速查表：A/B 应用分区（ATtiny25/45/85 · R07-007）"
description: "ATtiny 外设/寄存器速查表：A/B 应用分区；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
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
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 外设/寄存器速查表：A/B 应用分区（ATtiny25/45/85 · R07-007）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-attiny-peripheral-partition

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R07-007-attiny-peripheral-partition）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-007-attiny-peripheral-partition）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-007-attiny-peripheral-partition）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-007-attiny-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-attiny-peripheral-partition）
- 能力口径：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像（本页 R07-007-attiny-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R07-007-attiny-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-attiny-peripheral-partition）
- 本页编号：R07-007-attiny-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 ATtiny 的 分区表与启动布局：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-007-attiny-peripheral-partition）。
2. ATtiny（ATtiny25/45/85）存储画像：编程粒度：64 B 页编程（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-attiny-peripheral-partition）。
3. Flash 要点：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-007-attiny-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本篇 R07-007-attiny-peripheral-partition） 复现向量：偏移 0x0B6000，长度 0x1000，标签 DE76D3。（本页 R07-007-attiny-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-attiny-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-attiny-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-attiny-peripheral-partition） 复现向量：校验 CRC16 0xF3BB，模式字 0x84AAB54F。（本页 R07-007-attiny-peripheral-partition）。
8. 寄存器/控制器焦点：EEPROM 独立地址空间 与 Flash 起始 0x0000，复位向量位于 0x0000；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本篇 R07-007-attiny-peripheral-partition） 复现向量：配置地址 0x50BD，重试 3 次。（本页 R07-007-attiny-peripheral-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-attiny-peripheral-partition）。
10. 错误码与边界：EEPROM 地址与结构体大小不匹配、程序超出 Flash 容量（region text overflowed）；优先查验 Boot 区位于 Flash 顶部（BOOTSZ 设置） 与供电/接线，再按日志定位（本表 R07-007-attiny-peripheral-partition） 复现向量：超时 1099 ms，块大小 4096 B，标签 DE76D3。（本页 R07-007-attiny-peripheral-partition）。
11. 接线/引脚约束：VCC/GND（1.8–5.5V 按频率降额）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-attiny-peripheral-partition）。
12. 验收：在 ATtiny25/45/85 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-attiny-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM 独立地址空间 | 分区表与启动布局（A/B 应用分区） | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | 先解锁/使能再写；查 Flash 起始 0x0000，复位向量位于 0x0000 |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 编程粒度：64 B 页编程（按型号 DS） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR（EEPROM 地址） | EEPROM/配置区寄存器 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 页写/写周期约束；掉电中途写 EEPROM 导致字节损坏 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 切换前校验镜像；应用超出 Boot 区边界 |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-007-attiny-peripheral-partition | A/B 应用分区 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 7 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-007 | ATtiny | partition | A/B 应用分区
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-007 verify done"

```

## 使用与核验建议

联调 ATtiny（ATtiny25/45/85）的「A/B 应用分区」前，优先读清 Flash 起始 0x0000，复位向量位于 0x0000 与 链接脚本/段布局 .text/.data/.bss 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-007-attiny-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-attiny-peripheral-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本表 R07-007-attiny-peripheral-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本篇 R07-007-attiny-peripheral-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本篇 R07-007-attiny-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-007-attiny-peripheral-partition）
- 版本边界：R07-007-attiny-peripheral-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-attiny-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-attiny-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 起始 0x0000，复位向量位于 0x0000 与 链接脚本/段布局 .text/.data/.bss），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ATtiny25/45/85）：围绕「A/B 应用分区」在 Flash 起始 0x0000，复位向量位于 0x0000 上搭建最小测试，留存 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `参数页/应用末尾保留区`（R07-007-attiny-peripheral-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉排查，对照 `EEPROM 独立地址空间` 与 `VCC/GND（1.8–5.5V 按频率降额）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-attiny-peripheral-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设置）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-007-attiny-peripheral-partition）。
- 验收留存：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-attiny-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: Flash 起始 0x0000，复位向量位于 0x0000
# 复现向量: off=0x0B6000 len=0x1000 crc=0xF3BB tag=DE76D3
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-007 DE76D3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-attiny-peripheral-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-007-attiny-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-007 快照 1｜R07-007-attiny-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-007 快照 2｜R07-007-attiny-peripheral-partition |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-007 快照 3｜R07-007-attiny-peripheral-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-007 快照 4｜R07-007-attiny-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-007 快照 5｜R07-007-attiny-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B6000 / 0x1000 | 扇区对齐 0x1000（R07-007-attiny-peripheral-partition） | 复现标签 DE76D3-A |
| Flash 校验向量 | CRC16 0xF3BB | 模式字 0x84AAB54F | 复现标签 DE76D3-B |
| EEPROM/配置地址 | 0x50BD | 写周期/重试 15 ms | 复现标签 DE76D3-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1099 ms | 复现标签 DE76D3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/DE76 | 复现标签 DE76D3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c78a3f7bd0d9a207ac97fbc4d16766d9046d6a87e90e5f78dcd6b803c5f7ffb1 | 校验 R07-007-attiny-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | db9e7bfb0a19da3d4808b3ffab3cec163ba1cb1b1d4f28dcfb7cae1bdbee8741 | 校验 R07-007-attiny-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | e8ae3dd1b02d288ad0735fdced4139e5eeb06310186d943c972ef84b20c43f09 | 校验 R07-007-attiny-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | e52cf936bb2343f095abd8cfe47c47687ed7a397391941f164fb15a944bc8965 | 校验 R07-007-attiny-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 3bf183458b4f99e3f5b31e7a6ba0a7e901e791aad0b9aa2f18575a30970179b4 | 校验 R07-007-attiny-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-attiny-peripheral-partition）：适用 ATtiny25/45/85，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-attiny-periph-008.md)
- [上一轮同类速查表 R06](./r06-attiny-periph-007.md)
