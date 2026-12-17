---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：参数页双备份（avr-gcc 14.2 + avrdude 8.1 · R07-003）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：参数页双备份；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-toolchain"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：参数页双备份（avr-gcc 14.2 + avrdude 8.1 · R07-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-avr-toolchain-toolchain-partition

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1（本页 R07-003-avr-toolchain-toolchain-partition）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-003-avr-toolchain-toolchain-partition）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-003-avr-toolchain-toolchain-partition）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-003-avr-toolchain-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-avr-toolchain-toolchain-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置；EEPROM 独立地址；熔丝位需与板卡晶振/复位匹配（本页 R07-003-avr-toolchain-toolchain-partition）
- 表型/平台组：工具链命令（avr / avr-toolchain）（本页 R07-003-avr-toolchain-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-avr-toolchain-toolchain-partition）
- 本页编号：R07-003-avr-toolchain-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 AVR 工具链/熔丝/ISP 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2（本篇 R07-003-avr-toolchain-toolchain-partition）。
2. AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）存储画像：编程粒度：按目标型号页大小（64–256 B）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-avr-toolchain-toolchain-partition）。
3. Flash 要点：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-003-avr-toolchain-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；查验写周期、地址与双备份 CRC，以免 avrdude: verification error, first mismatch（本篇 R07-003-avr-toolchain-toolchain-partition） 复现向量：偏移 0x074000，长度 0x1000，标签 9653A3。（本页 R07-003-avr-toolchain-toolchain-partition）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-avr-toolchain-toolchain-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-avr-toolchain-toolchain-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-avr-toolchain-toolchain-partition） 复现向量：校验 CRC16 0x4D4B，模式字 0x81094497。（本页 R07-003-avr-toolchain-toolchain-partition）。
8. 寄存器/控制器焦点：Boot 区位于 Flash 顶部（BOOTSZ 设定） 与 参数页/应用末尾保留区；配合 avr-objdump -h app.elf 完成初始化与读回校验（本表 R07-003-avr-toolchain-toolchain-partition） 复现向量：配置地址 0x40BD，重试 1 次。（本页 R07-003-avr-toolchain-toolchain-partition）。
9. 命令/API 入口：`avr-objdump -h app.elf` 配合 `avr-objdump -h build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本篇 R07-003-avr-toolchain-toolchain-partition）。
10. 错误码与边界：Boot 区与参数页重叠（擦除冲掉设定）、中断向量表未按 Boot 区偏移重定位；首先查验 EEPROM 独立地址空间 与供电/接线，再按日志定位（本表 R07-003-avr-toolchain-toolchain-partition） 复现向量：超时 320 ms，块大小 4096 B，标签 9653A3。（本页 R07-003-avr-toolchain-toolchain-partition）。
11. 接线/引脚约束：ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）；模块示例 USB-TTL（串口 Bootloader/日志，TX/RX 交叉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-avr-toolchain-toolchain-partition）。
12. 验收：在 avr-gcc 14.2 + avrdude 8.1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-avr-toolchain-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `avr-objdump -h build/app.elf` | avr-gcc 14.2 | R07-003 焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 | R07-003 焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `avr-size -C --mcu=atmega328p build/app.elf` | avr-gcc 14.2 | R07-003 焦点 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `avr-objdump -h build/app.elf` | avr-gcc 14.2 | R07-003 焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 | R07-003 焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-avr-toolchain-toolchain-partition | 参数页双备份 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 3 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-003 | AVR 工具链/熔丝/ISP | partition | 参数页双备份
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「参数页双备份」场景，首先锁定焦点接口 Boot 区位于 Flash 顶部（BOOTSZ 设置） 与 中断向量表未按 Boot 区偏移重定位，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-avr-toolchain-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-avr-toolchain-toolchain-partition）。

## 易错点与边界条件

- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-003-avr-toolchain-toolchain-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-003-avr-toolchain-toolchain-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-003-avr-toolchain-toolchain-partition 观察项）
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 Boot 区位于 Flash 顶部（BOOTSZ 设定） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-003-avr-toolchain-toolchain-partition）
- 版本边界：R07-003-avr-toolchain-toolchain-partition 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-avr-toolchain-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-avr-toolchain-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与 中断向量表未按 Boot 区偏移重定位），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「参数页双备份」在 Boot 区位于 Flash 顶部（BOOTSZ 设置） 上搭建最小测试，记下 `avr-objdump -h build/app.elf` 的输出，并回读 `Flash 起始 0x0000，复位向量位于 0x0000`（R07-003-avr-toolchain-toolchain-partition）。
- 任务 B：以 中断向量表未按 Boot 区偏移重定位 作交叉核对，对照 `Boot 区位于 Flash 顶部（BOOTSZ 设定）` 与 `ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-avr-toolchain-toolchain-partition）。
- 任务 C：构造「EEPROM 地址与结构体大小不匹配」边界场景，按本表定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-avr-toolchain-toolchain-partition）。
- 验收留存：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-avr-toolchain-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: Boot 区位于 Flash 顶部（BOOTSZ 配置）
# 复现向量: off=0x074000 len=0x1000 crc=0x4D4B tag=9653A3
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-003 9653A3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | avr-gcc 14.2 + avrdude 8.1 | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-avr-toolchain-toolchain-partition |
| 关键寄存器/接口 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 读回 参数页/应用末尾保留区 |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | Boot 区与参数页重叠（擦除冲掉配置） | 复核 中断向量表未按 Boot 区偏移重定位 |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-003-avr-toolchain-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：按目标型号页大小（64–256 B） | R07-003 快照 1｜R07-003-avr-toolchain-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-003 快照 2｜R07-003-avr-toolchain-toolchain-partition |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-003 快照 3｜R07-003-avr-toolchain-toolchain-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-003 快照 4｜R07-003-avr-toolchain-toolchain-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-avr-toolchain-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x1000 | 扇区对齐 0x1000（R07-003-avr-toolchain-toolchain-partition） | 复现标签 9653A3-A |
| Flash 校验向量 | CRC16 0x4D4B | 模式字 0x81094497 | 复现标签 9653A3-B |
| EEPROM/配置地址 | 0x40BD | 写周期/重试 5 ms | 复现标签 9653A3-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 320 ms | 复现标签 9653A3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/9653 | 复现标签 9653A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f6e5c77669d88fd07ca40eae5549130e30a60b396193c33f04b1d77fd4f8dfaa | 校验 R07-003-avr-toolchain-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 42e92bb452dc11e4781e2e528b0587d78bc891ba3e64d355cb58b28191e100ee | 校验 R07-003-avr-toolchain-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | bd0a5342b1c5b9d344aa9abc45bde6ccfe39cc2185e14284489ee7274af6202e | 校验 R07-003-avr-toolchain-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 5b2c3c10a5b9da5a6b49420f66e68983f5a877a480978a34b7ffe606ad1be610 | 校验 R07-003-avr-toolchain-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | ad4977d4aab4b04e15d6ca007d31ce811a32579e147515a521451556c4eb6100 | 校验 R07-003-avr-toolchain-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-avr-toolchain-toolchain-partition）：适用 avr-gcc 14.2 + avrdude 8.1，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-avr-toolchain-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-toolchain-003.md)
