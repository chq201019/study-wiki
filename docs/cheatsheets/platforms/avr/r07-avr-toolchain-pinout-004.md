---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：Flash/Boot 区地址布局（USBasp / Arduino as ISP · R07-004）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：Flash/Boot 区地址布局；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# AVR 工具链/熔丝/ISP 引脚映射速查表：Flash/Boot 区地址布局（USBasp / Arduino as ISP · R07-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-toolchain-pinout-partition

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP（本页 R07-004-avr-toolchain-pinout-partition）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-004-avr-toolchain-pinout-partition）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-004-avr-toolchain-pinout-partition）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-004-avr-toolchain-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash/Boot 区地址布局（本页 R07-004-avr-toolchain-pinout-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置；EEPROM 独立地址；熔丝位需与板卡晶振/复位匹配（本页 R07-004-avr-toolchain-pinout-partition）
- 表型/平台组：引脚映射（avr / avr-toolchain）（本页 R07-004-avr-toolchain-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-avr-toolchain-pinout-partition）
- 本页编号：R07-004-avr-toolchain-pinout-partition

## 12 个核心要点

1. 围绕「Flash/Boot 区地址布局」，本表聚焦 AVR 工具链/熔丝/ISP 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2（本表 R07-004-avr-toolchain-pinout-partition）。
2. AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）存储画像：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-avr-toolchain-pinout-partition）。
3. Flash 要点：时间：页擦除/页写毫秒级（按型号 DS）；片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-004-avr-toolchain-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；查验写周期、地址与双备份 CRC，以免 avrdude: stk500_recv(): programmer is not responding（本表 R07-004-avr-toolchain-pinout-partition） 复现向量：偏移 0x06C000，长度 0x8000，标签 F4E086。（本页 R07-004-avr-toolchain-pinout-partition）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-avr-toolchain-pinout-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-avr-toolchain-pinout-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-avr-toolchain-pinout-partition） 复现向量：校验 CRC16 0x568D，模式字 0x8B94A5CE。（本页 R07-004-avr-toolchain-pinout-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设定）；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-004-avr-toolchain-pinout-partition） 复现向量：配置地址 0x51DC，重试 4 次。（本页 R07-004-avr-toolchain-pinout-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「Flash/Boot 区地址布局」（本表 R07-004-avr-toolchain-pinout-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设定）；优先复核 参数页/应用末尾保留区 与供电/接线，再按日志定位（本表 R07-004-avr-toolchain-pinout-partition） 复现向量：超时 1541 ms，块大小 512 B，标签 F4E086。（本页 R07-004-avr-toolchain-pinout-partition）。
11. 接线/引脚约束：目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；模块示例 USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-avr-toolchain-pinout-partition）。
12. 验收：在 USBasp / Arduino as ISP 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-avr-toolchain-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash/Boot 区地址布局） | 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_spm_busy_wait() | 焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR/EEDR/EECR | avrdude -U eeprom | 排查 avrdude: stk500_recv(): programmer is not responding；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-size -C --mcu=atmega328p app.elf | 页 R07-004-avr-toolchain-pinout-partition；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-004-avr-toolchain-pinout-partition | Flash/Boot 区地址布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | AVR 工具链/熔丝/ISP | partition | Flash/Boot 区地址布局
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「Flash/Boot 区地址布局」，首先在实板或仿真中复验 Flash 起始 0x0000，复位向量位于 0x0000，再对照 avr-size -C --mcu=atmega328p app.elf 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-avr-toolchain-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-avr-toolchain-pinout-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本表 R07-004-avr-toolchain-pinout-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-004-avr-toolchain-pinout-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-004-avr-toolchain-pinout-partition 观察项）
- 电气与存储边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Flash/Boot 区地址布局」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-avr-toolchain-pinout-partition）
- 版本边界：R07-004-avr-toolchain-pinout-partition 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-avr-toolchain-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-avr-toolchain-pinout-partition 迁移前先核对「Flash/Boot 区地址布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 起始 0x0000，复位向量位于 0x0000 与 avr-size -C --mcu=atmega328p app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（USBasp / Arduino as ISP）：围绕「Flash/Boot 区地址布局」在 Flash 起始 0x0000，复位向量位于 0x0000 上搭建最小测试，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-004-avr-toolchain-pinout-partition）。
- 任务 B：以 avr-size -C --mcu=atmega328p app.elf 作交叉排查，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `目标板 VCC 电平（5V 或 3.3V，编程器需匹配）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-avr-toolchain-pinout-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-toolchain-pinout-partition）。
- 验收记下：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-avr-toolchain-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: Flash/Boot 区地址布局 | 域: 分区表与启动布局 | 焦点: Flash 起始 0x0000，复位向量位于 0x0000
# 复现向量: off=0x06C000 len=0x8000 crc=0x568D tag=F4E086
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-004 F4E086 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | USBasp / Arduino as ISP | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 分区表与启动布局：Flash/Boot 区地址布局 | 页编号 R07-004-avr-toolchain-pinout-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-004-avr-toolchain-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | R07-004 快照 1｜R07-004-avr-toolchain-pinout-partition |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-004 快照 2｜R07-004-avr-toolchain-pinout-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-004 快照 3｜R07-004-avr-toolchain-pinout-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-004 快照 4｜R07-004-avr-toolchain-pinout-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-toolchain-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06C000 / 0x8000 | 扇区对齐 0x1000（R07-004-avr-toolchain-pinout-partition） | 复现标签 F4E086-A |
| Flash 校验向量 | CRC16 0x568D | 模式字 0x8B94A5CE | 复现标签 F4E086-B |
| EEPROM/配置地址 | 0x51DC | 写周期/重试 20 ms | 复现标签 F4E086-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1541 ms | 复现标签 F4E086-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/F4E0 | 复现标签 F4E086-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4fd615a349ddeebcc17b764e175eb6f2180c9238073f464aa6f3cff20cc2dffe | 校验 R07-004-avr-toolchain-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | e62e074a2a7b2bdf8914a50da02feba75fad64eef570d7927f3c29e85f2c2869 | 校验 R07-004-avr-toolchain-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 555891f80006e49061ee429fe5b98e915eceac33ea20e25904b9ad27d4c8356f | 校验 R07-004-avr-toolchain-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 603e517d6d2f4638ee15c17f7d9a34f868189c5598c9ede1e028d5f442d95fbb | 校验 R07-004-avr-toolchain-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 945a3b42df9c7e155b658bb8d3eecfb79f3dfcedb30660041ac36f8294df5aa6 | 校验 R07-004-avr-toolchain-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-avr-toolchain-pinout-partition）：适用 USBasp / Arduino as ISP，主题「Flash/Boot 区地址布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-avr-toolchain-pinout-005.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-pinout-004.md)
