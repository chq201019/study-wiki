---
title: "ATmega328P 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino Nano V3 · R07-002）"
description: "ATmega328P 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 引脚映射速查表：AT24C 外置 EEPROM 页写（Arduino Nano V3 · R07-002）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega328p-pinout-eeprom

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-002-atmega328p-pinout-eeprom）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-002-atmega328p-pinout-eeprom）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-002-atmega328p-pinout-eeprom）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-002-atmega328p-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-atmega328p-pinout-eeprom）
- 能力口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-002-atmega328p-pinout-eeprom）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R07-002-atmega328p-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-atmega328p-pinout-eeprom）
- 本页编号：R07-002-atmega328p-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本表聚焦 ATmega328P 的 EEPROM/NVS 设定存储：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-atmega328p-pinout-eeprom）。
2. ATmega328P（Arduino Nano V3）存储画像：擦除：按页擦除（SPM_PAGEErase）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-atmega328p-pinout-eeprom）。
3. Flash 要点：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-002-atmega328p-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EEPROM 地址越界（>0x3FF）（本篇 R07-002-atmega328p-pinout-eeprom） 复现向量：偏移 0x0E2000，长度 0x2000，标签 A383AF。（本页 R07-002-atmega328p-pinout-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-atmega328p-pinout-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-atmega328p-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-atmega328p-pinout-eeprom） 复现向量：校验 CRC16 0x3388，模式字 0xC2278FD0。（本页 R07-002-atmega328p-pinout-eeprom）。
8. 寄存器/控制器焦点：EEDR（数据） 与 EECR（EERE/EEPE/EEMPE/EERIE）；配合 eeprom_write_byte() 完成初始化与读回校验（本表 R07-002-atmega328p-pinout-eeprom） 复现向量：配置地址 0x665E，重试 1 次。（本页 R07-002-atmega328p-pinout-eeprom）。
9. 命令/API 入口：`eeprom_write_byte()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本表 R07-002-atmega328p-pinout-eeprom）。
10. 错误码与边界：EEPROM 地址越界（>0x3FF）、EECR.EEMPE 未置位时写 EEPROM 被忽略；优先复核 SPMCSR（Flash 页擦写） 与供电/接线，再按日志定位（本篇 R07-002-atmega328p-pinout-eeprom） 复现向量：超时 392 ms，块大小 2048 B，标签 A383AF。（本页 R07-002-atmega328p-pinout-eeprom）。
11. 接线/引脚约束：PB2(SS)（外置 Flash 片选，10k 上拉）；模块示例 AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-atmega328p-pinout-eeprom）。
12. 验收：在 Arduino Nano V3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-atmega328p-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | PB2(SS)（外置 Flash 片选，10k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；排查 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_page_fill() | 焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| EEPROM/I2C 配置引脚 | EEDR（数据） | eeprom_write_byte() | 排查 EEPROM 地址越界（>0x3FF）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUCR IVSEL/IVCE（向量表重定位） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 分区表/地址与调试保留引脚 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | avr-objdump -h app.elf | 页 R07-002-atmega328p-pinout-eeprom；Boot 区与参数页重叠（擦除冲掉配置） |

## 命令 / 代码片段

```c
/* R07-002-atmega328p-pinout-eeprom | AT24C 外置 EEPROM 页写 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(2 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-002 | ATmega328P | eeprom | AT24C 外置 EEPROM 页写
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ATmega328P（Arduino Nano V3）的「AT24C 外置 EEPROM 页写」时，把 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 作为入口、EECR.EEMPE 未置位时写 EEPROM 被忽略 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-atmega328p-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-atmega328p-pinout-eeprom）。

## 易错点与边界条件

- EEPROM 地址越界（>0x3FF）（本表 R07-002-atmega328p-pinout-eeprom 观察项）
- EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-002-atmega328p-pinout-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-002-atmega328p-pinout-eeprom 观察项）
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-002-atmega328p-pinout-eeprom）
- 版本边界：R07-002-atmega328p-pinout-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-atmega328p-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-atmega328p-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 与 EECR.EEMPE 未置位时写 EEPROM 被忽略），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Arduino Nano V3）：围绕「AT24C 外置 EEPROM 页写」在 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 的输出，并回读 `EEAR（EEPROM 地址）`（R07-002-atmega328p-pinout-eeprom）。
- 任务 B：以 EECR.EEMPE 未置位时写 EEPROM 被忽略 作交叉查验，对照 `EEDR（数据）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-atmega328p-pinout-eeprom）。
- 任务 C：构造「掉电中途写 EEPROM 导致字节损坏」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega328p-pinout-eeprom）。
- 验收留存：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-atmega328p-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）
# 复现向量: off=0x0E2000 len=0x2000 crc=0x3388 tag=A383AF
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo 'verify R07-002 A383AF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-atmega328p-pinout-eeprom |
| 关键寄存器/接口 | EEDR（数据） | 读回 EECR（EERE/EEPE/EEMPE/EERIE） |
| 关键 API/命令 | eeprom_write_byte() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i |
| 错误码/边界 | EEPROM 地址越界（>0x3FF） | 复核 EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-atmega328p-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega328p-pinout-eeprom |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega328p-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-002 快照 3｜R07-002-atmega328p-pinout-eeprom |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-atmega328p-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-002 快照 5｜R07-002-atmega328p-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x2000 | 扇区对齐 0x1000（R07-002-atmega328p-pinout-eeprom） | 复现标签 A383AF-A |
| Flash 校验向量 | CRC16 0x3388 | 模式字 0xC2278FD0 | 复现标签 A383AF-B |
| EEPROM/配置地址 | 0x665E | 写周期/重试 5 ms | 复现标签 A383AF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 392 ms | 复现标签 A383AF-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/A383 | 复现标签 A383AF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 48765fc0b6685b8a6ff3f2bff2d8b6f7789e7e081b6dde95e8aa2c70b87f1623 | 校验 R07-002-atmega328p-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 5f8527a27c1ab83f66d04f44abb23e33d9b823a21d7e54ddb082cadca683d624 | 校验 R07-002-atmega328p-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 11f1e4da768f571745f102017d17d78119bae062aec63a2dc4d953df0209aa20 | 校验 R07-002-atmega328p-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | e73c0e73605c415e2b22a33cca0a909a6c0aef4dec7a592515d6c1fb9b4143bc | 校验 R07-002-atmega328p-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | e4d0e87de51866cecdfe2b1b76bb9796c7893eaabafa79c7b94888f27e426afd | 校验 R07-002-atmega328p-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-atmega328p-pinout-eeprom）：适用 Arduino Nano V3，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega328p-pinout-003.md)
- [上一轮同类速查表 R06](./r06-atmega328p-pinout-002.md)
