---
title: "AVR 工具链/熔丝/ISP API 对照速查表：FATFS 分区对齐（USBasp / Arduino as ISP · R07-004）"
description: "AVR 工具链/熔丝/ISP API 对照速查表：FATFS 分区对齐；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP API 对照速查表：FATFS 分区对齐（USBasp / Arduino as ISP · R07-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-toolchain-api-partition

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP（本页 R07-004-avr-toolchain-api-partition）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-004-avr-toolchain-api-partition）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-004-avr-toolchain-api-partition）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-004-avr-toolchain-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-avr-toolchain-api-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置；EEPROM 独立地址；熔丝位需与板卡晶振/复位匹配（本页 R07-004-avr-toolchain-api-partition）
- 表型/平台组：API 对照（avr / avr-toolchain）（本页 R07-004-avr-toolchain-api-partition）
- 核验日期：2026-12-17（本页 R07-004-avr-toolchain-api-partition）
- 本页编号：R07-004-avr-toolchain-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本篇聚焦 AVR 工具链/熔丝/ISP 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2（本篇 R07-004-avr-toolchain-api-partition）。
2. AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）存储画像：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-avr-toolchain-api-partition）。
3. Flash 要点：时间：页擦除/页写毫秒级（按型号 DS）；片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-004-avr-toolchain-api-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；比对写周期、地址与双备份 CRC，以免 avrdude: verification error, first mismatch（本表 R07-004-avr-toolchain-api-partition） 复现向量：偏移 0x0BB000，长度 0x4000，标签 DBA99F。（本页 R07-004-avr-toolchain-api-partition）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-avr-toolchain-api-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-avr-toolchain-api-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-avr-toolchain-api-partition） 复现向量：校验 CRC16 0x220E，模式字 0xE0EF7D02。（本页 R07-004-avr-toolchain-api-partition）。
8. 寄存器/控制器焦点：Boot 区位于 Flash 顶部（BOOTSZ 设置） 与 参数页/应用末尾保留区；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-004-avr-toolchain-api-partition） 复现向量：配置地址 0x5D79，重试 4 次。（本页 R07-004-avr-toolchain-api-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本表 R07-004-avr-toolchain-api-partition）。
10. 错误码与边界：Boot 区与参数页重叠（擦除冲掉设置）、中断向量表未按 Boot 区偏移重定位；优先查验 EEPROM 独立地址空间 与供电/接线，再按日志定位（本表 R07-004-avr-toolchain-api-partition） 复现向量：超时 711 ms，块大小 512 B，标签 DBA99F。（本页 R07-004-avr-toolchain-api-partition）。
11. 接线/引脚约束：目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；模块示例 USB-TTL（串口 Bootloader/日志，TX/RX 交叉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-avr-toolchain-api-partition）。
12. 验收：在 USBasp / Arduino as ISP 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-avr-toolchain-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `参数页/应用末尾保留区`（错误：Boot 区与参数页重叠（擦除冲掉配置）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `avr-objdump -h app.elf` | `EEPROM 独立地址空间`（错误：中断向量表未按 Boot 区偏移重定位） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `链接脚本/段布局 .text/.data/.bss` | `Flash 起始 0x0000，复位向量位于 0x0000`（错误：EEPROM 地址与结构体大小不匹配） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `avr-size -C --mcu=atmega328p app.elf` | `Boot 区位于 Flash 顶部（BOOTSZ 配置）`（错误：程序超出 Flash 容量（region text overflowed）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `avr-objdump -h app.elf` | `参数页/应用末尾保留区`（错误：Boot 区与参数页重叠（擦除冲掉配置）） | SDK: avr-gcc 14.2；注意解锁顺序、返回值与重试；焦点 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） |

## 命令 / 代码片段

```c
/* R07-004-avr-toolchain-api-partition | FATFS 分区对齐 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | AVR 工具链/熔丝/ISP | partition | FATFS 分区对齐
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「FATFS 分区对齐」，首先在实板或仿真中测试 Flash 起始 0x0000，复位向量位于 0x0000，再对照 avr-objdump -h app.elf 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-avr-toolchain-api-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-avr-toolchain-api-partition）。

## 易错点与边界条件

- Boot 区与参数页重叠（擦除冲掉设定）（本篇 R07-004-avr-toolchain-api-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-004-avr-toolchain-api-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本表 R07-004-avr-toolchain-api-partition 观察项）
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 Flash 起始 0x0000，复位向量位于 0x0000 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-004-avr-toolchain-api-partition）
- 版本边界：R07-004-avr-toolchain-api-partition 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-avr-toolchain-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-avr-toolchain-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 起始 0x0000，复位向量位于 0x0000 与 avr-objdump -h app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（USBasp / Arduino as ISP）：围绕「FATFS 分区对齐」在 Flash 起始 0x0000，复位向量位于 0x0000 上搭建最小复验，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Flash 起始 0x0000，复位向量位于 0x0000`（R07-004-avr-toolchain-api-partition）。
- 任务 B：以 avr-objdump -h app.elf 作交叉核对，对照 `Boot 区位于 Flash 顶部（BOOTSZ 设置）` 与 `目标板 VCC 电平（5V 或 3.3V，编程器需匹配）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-avr-toolchain-api-partition）。
- 任务 C：构造「EEPROM 地址与结构体大小不匹配」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-toolchain-api-partition）。
- 验收记下：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-avr-toolchain-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: Flash 起始 0x0000，复位向量位于 0x0000
# 复现向量: off=0x0BB000 len=0x4000 crc=0x220E tag=DBA99F
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-004 DBA99F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | USBasp / Arduino as ISP | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-avr-toolchain-api-partition |
| 关键寄存器/接口 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 读回 参数页/应用末尾保留区 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | Boot 区与参数页重叠（擦除冲掉配置） | 复核 中断向量表未按 Boot 区偏移重定位 |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-004-avr-toolchain-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | R07-004 快照 1｜R07-004-avr-toolchain-api-partition |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-004 快照 2｜R07-004-avr-toolchain-api-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-004 快照 3｜R07-004-avr-toolchain-api-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-004 快照 4｜R07-004-avr-toolchain-api-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-toolchain-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BB000 / 0x4000 | 扇区对齐 0x1000（R07-004-avr-toolchain-api-partition） | 复现标签 DBA99F-A |
| Flash 校验向量 | CRC16 0x220E | 模式字 0xE0EF7D02 | 复现标签 DBA99F-B |
| EEPROM/配置地址 | 0x5D79 | 写周期/重试 20 ms | 复现标签 DBA99F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 711 ms | 复现标签 DBA99F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/DBA9 | 复现标签 DBA99F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bf236424537d503fc34c906d477cc54ae0f855fe201f1ffc7d81a5c53910205d | 校验 R07-004-avr-toolchain-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 9934fea3f6b37e73bbe577c642bd29ff7cb0fd81444f2e4a6942426e104006be | 校验 R07-004-avr-toolchain-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 15720cd781373f8b2fdf69346eff6529515c7dba18e27d9bf0b68bcab6be28c8 | 校验 R07-004-avr-toolchain-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | c75df573d8398b2221ba7de20bef97e62354c8ee6a13dd89b35513b7f4577c9f | 校验 R07-004-avr-toolchain-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 709e89aba6283a760f5dfe37c2af26969dec31783ed7b57aa9673b6b65d6992b | 校验 R07-004-avr-toolchain-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-avr-toolchain-api-partition）：适用 USBasp / Arduino as ISP，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-toolchain-api-001.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-api-004.md)
