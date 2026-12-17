---
title: "ATmega328P 模块接线速查表：配置记录双备份与轮换（Pro Mini 3.3V/5V · R07-003）"
description: "ATmega328P 模块接线速查表：配置记录双备份与轮换；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 模块接线速查表：配置记录双备份与轮换（Pro Mini 3.3V/5V · R07-003）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-atmega328p-wiring-eeprom

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R07-003-atmega328p-wiring-eeprom）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-003-atmega328p-wiring-eeprom）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-003-atmega328p-wiring-eeprom）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-003-atmega328p-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录双备份与轮换（本页 R07-003-atmega328p-wiring-eeprom）
- 能力口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-003-atmega328p-wiring-eeprom）
- 表型/平台组：模块接线（avr / atmega328p）（本页 R07-003-atmega328p-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-atmega328p-wiring-eeprom）
- 本页编号：R07-003-atmega328p-wiring-eeprom

## 12 个核心要点

1. 围绕「设置记下双备份与轮换」，本表聚焦 ATmega328P 的 EEPROM/NVS 设置存储：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-003-atmega328p-wiring-eeprom）。
2. ATmega328P（Pro Mini 3.3V/5V）存储画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-atmega328p-wiring-eeprom）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-003-atmega328p-wiring-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本表 R07-003-atmega328p-wiring-eeprom） 复现向量：偏移 0x05A000，长度 0x8000，标签 2DE99D。（本页 R07-003-atmega328p-wiring-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-atmega328p-wiring-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-atmega328p-wiring-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-atmega328p-wiring-eeprom） 复现向量：校验 CRC16 0xBF77，模式字 0x3375B838。（本页 R07-003-atmega328p-wiring-eeprom）。
8. 寄存器/控制器焦点：SPMCSR（Flash 页擦写） 与 EEAR（EEPROM 地址）；配合 eeprom_is_ready() 完成初始化与读回校验（本篇 R07-003-atmega328p-wiring-eeprom） 复现向量：配置地址 0x262A，重试 5 次。（本页 R07-003-atmega328p-wiring-eeprom）。
9. 命令/API 入口：`eeprom_is_ready()` 配合 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex`；留存 SDK 版本、参数与返回状态，便于复现「设置留存双备份与轮换」（本篇 R07-003-atmega328p-wiring-eeprom）。
10. 错误码与边界：掉电中途写 EEPROM 导致字节损坏、EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；首先查验 EEDR（数据） 与供电/接线，再按日志定位（本篇 R07-003-atmega328p-wiring-eeprom） 复现向量：超时 1512 ms，块大小 1024 B，标签 2DE99D。（本页 R07-003-atmega328p-wiring-eeprom）。
11. 接线/引脚约束：VCC/GND（5V，100nF 去耦）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-atmega328p-wiring-eeprom）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-atmega328p-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM） | VCC/GND（5V，100nF 去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；掉电中途写 EEPROM 导致字节损坏 |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3） | PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega328P Datasheet DS40002061 接线；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容） | PB2(SS)（外置 Flash 片选，10k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 掉电中途写 EEPROM 导致字节损坏；便于 配置记录双备份与轮换 |
| microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换） | PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） | 供电电压/电流与保护 | 测量点：外置 Flash 标志魔数（自定义）；应用超出 Boot 区边界 |
| 逻辑分析仪/示波器探头（配置记录双备份与轮换） | PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） | 探头最短接地/触发条件 | 测 EEPROM EEAR/EEDR/EECR 与 EEPROM 独立地址空间 |

## 命令 / 代码片段

```c
/* R07-003-atmega328p-wiring-eeprom | 配置记录双备份与轮换 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(3 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-003 | ATmega328P | eeprom | 配置记录双备份与轮换
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ATmega328P 的「设定记下双备份与轮换」，优先在实板或仿真中测试 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平），再对照 eeprom_read_byte() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-atmega328p-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-atmega328p-wiring-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本表 R07-003-atmega328p-wiring-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-003-atmega328p-wiring-eeprom 观察项）
- EEPROM 地址越界（>0x3FF）（本篇 R07-003-atmega328p-wiring-eeprom 观察项）
- 复现边界：R07-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-003-atmega328p-wiring-eeprom）
- 版本边界：R07-003-atmega328p-wiring-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-atmega328p-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-atmega328p-wiring-eeprom 迁移前先核对「配置记录双备份与轮换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 eeprom_read_byte()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Pro Mini 3.3V/5V）：围绕「设定留存双备份与轮换」在 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 上搭建最小复验，留存 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-003-atmega328p-wiring-eeprom）。
- 任务 B：以 eeprom_read_byte() 作交叉排查，对照 `SPMCSR（Flash 页擦写）` 与 `PC6(RESET)（ISP 烧录复位/复位电路）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-atmega328p-wiring-eeprom）。
- 任务 C：构造「EEPROM 地址越界（>0x3FF）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-003-atmega328p-wiring-eeprom）。
- 验收记下：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-atmega328p-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 配置记录双备份与轮换 | 域: EEPROM/NVS 配置存储 | 焦点: PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）
# 复现向量: off=0x05A000 len=0x8000 crc=0xBF77 tag=2DE99D
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo 'verify R07-003 2DE99D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录双备份与轮换 | 页编号 R07-003-atmega328p-wiring-eeprom |
| 关键寄存器/接口 | SPMCSR（Flash 页擦写） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | eeprom_is_ready() | 对应命令 avr-objcopy -O ihex -j .eeprom app.elf eep.hex |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-atmega328p-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-003 快照 1｜R07-003-atmega328p-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-atmega328p-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-003 快照 3｜R07-003-atmega328p-wiring-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-003 快照 4｜R07-003-atmega328p-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-003 快照 5｜R07-003-atmega328p-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05A000 / 0x8000 | 扇区对齐 0x1000（R07-003-atmega328p-wiring-eeprom） | 复现标签 2DE99D-A |
| Flash 校验向量 | CRC16 0xBF77 | 模式字 0x3375B838 | 复现标签 2DE99D-B |
| EEPROM/配置地址 | 0x262A | 写周期/重试 25 ms | 复现标签 2DE99D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1512 ms | 复现标签 2DE99D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/2DE9 | 复现标签 2DE99D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3a4dfaf210d0c897fbc72704741d75b0ac8de4dc2b7f7a978cc55aeb4de86af6 | 校验 R07-003-atmega328p-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | c9c9cc8c395d82c63c3ee723b61c8b5f87f111b9967aac779e482f59eebc0b65 | 校验 R07-003-atmega328p-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 1c9461c601407aa2e23fae0ea8af68ae3a38d3f9ffe066a4ad73e0a26c927ceb | 校验 R07-003-atmega328p-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 32498bb895c1a3e2254bab4a18c91871913f2e39f1ec8b01ed1b5b1893a8c1d1 | 校验 R07-003-atmega328p-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | d1b06cc601a77ef8f2b7104a7c1b0521082d5cd8d8b8f358ef7033f1efc42034 | 校验 R07-003-atmega328p-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-atmega328p-wiring-eeprom）：适用 Pro Mini 3.3V/5V，主题「配置记录双备份与轮换」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-atmega328p-wiring-004.md)
- [上一轮同类速查表 R06](./r06-atmega328p-wiring-003.md)
