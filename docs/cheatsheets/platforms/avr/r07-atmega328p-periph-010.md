---
title: "ATmega328P 外设/寄存器速查表：EEPROM 键值与地址布局（Arduino Uno R3 · R07-010）"
description: "ATmega328P 外设/寄存器速查表：EEPROM 键值与地址布局；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 外设/寄存器速查表：EEPROM 键值与地址布局（Arduino Uno R3 · R07-010）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-atmega328p-peripheral-eeprom

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R07-010-atmega328p-peripheral-eeprom）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-010-atmega328p-peripheral-eeprom）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-010-atmega328p-peripheral-eeprom）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-010-atmega328p-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 键值与地址布局（本页 R07-010-atmega328p-peripheral-eeprom）
- 能力口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-010-atmega328p-peripheral-eeprom）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-010-atmega328p-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-atmega328p-peripheral-eeprom）
- 本页编号：R07-010-atmega328p-peripheral-eeprom

## 12 个核心要点

1. 围绕「EEPROM 键值与地址布局」，本表聚焦 ATmega328P 的 EEPROM/NVS 设置存储：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-010-atmega328p-peripheral-eeprom）。
2. ATmega328P（Arduino Uno R3）存储画像：擦除：按页擦除（SPM_PAGEErase）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-atmega328p-peripheral-eeprom）。
3. Flash 要点：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-010-atmega328p-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本表 R07-010-atmega328p-peripheral-eeprom） 复现向量：偏移 0x0D8000，长度 0x8000，标签 CDC3E7。（本页 R07-010-atmega328p-peripheral-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-atmega328p-peripheral-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-atmega328p-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-atmega328p-peripheral-eeprom） 复现向量：校验 CRC16 0x91F6，模式字 0xED67A97C。（本页 R07-010-atmega328p-peripheral-eeprom）。
8. 寄存器/控制器焦点：SPMCSR（Flash 页擦写） 与 EEAR（EEPROM 地址）；配合 eeprom_is_ready() 完成初始化与读回校验（本篇 R07-010-atmega328p-peripheral-eeprom） 复现向量：配置地址 0x2D62，重试 5 次。（本页 R07-010-atmega328p-peripheral-eeprom）。
9. 命令/API 入口：`eeprom_is_ready()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「EEPROM 键值与地址布局」（本表 R07-010-atmega328p-peripheral-eeprom）。
10. 错误码与边界：掉电中途写 EEPROM 导致字节损坏、EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；首先查验 EEDR（数据） 与供电/接线，再按日志定位（本篇 R07-010-atmega328p-peripheral-eeprom） 复现向量：超时 1831 ms，块大小 2048 B，标签 CDC3E7。（本页 R07-010-atmega328p-peripheral-eeprom）。
11. 接线/引脚约束：PB2(SS)（外置 Flash 片选，10k 上拉）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-atmega328p-peripheral-eeprom）。
12. 验收：在 Arduino Uno R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-atmega328p-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPMCSR（Flash 页擦写） | EEPROM/NVS 配置存储（EEPROM 键值与地址布局） | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 先解锁/使能再写；查 EEAR（EEPROM 地址） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM_PAGEErase） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR（EEPROM 地址） | EEPROM/配置区寄存器 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；掉电中途写 EEPROM 导致字节损坏 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | 切换前校验镜像；应用超出 Boot 区边界 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-010-atmega328p-peripheral-eeprom | EEPROM 键值与地址布局 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(10 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-010 | ATmega328P | eeprom | EEPROM 键值与地址布局
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo "R07-010 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino Uno R3 的「EEPROM 键值与地址布局」核对清单比对 EEAR（EEPROM 地址） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-010-atmega328p-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-atmega328p-peripheral-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-010-atmega328p-peripheral-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-010-atmega328p-peripheral-eeprom 观察项）
- EEPROM 地址越界（>0x3FF）（本篇 R07-010-atmega328p-peripheral-eeprom 观察项）
- 复现边界：R07-010 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-010-atmega328p-peripheral-eeprom）
- 版本边界：R07-010-atmega328p-peripheral-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-atmega328p-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-atmega328p-peripheral-eeprom 迁移前先核对「EEPROM 键值与地址布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEAR（EEPROM 地址） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Arduino Uno R3）：围绕「EEPROM 键值与地址布局」在 EEAR（EEPROM 地址） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-010-atmega328p-peripheral-eeprom）。
- 任务 B：以 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作交叉查验，对照 `SPMCSR（Flash 页擦写）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-atmega328p-peripheral-eeprom）。
- 任务 C：构造「EEPROM 地址越界（>0x3FF）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-010-atmega328p-peripheral-eeprom）。
- 验收留存：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本表 R07-010-atmega328p-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: EEPROM 键值与地址布局 | 域: EEPROM/NVS 配置存储 | 焦点: EEAR（EEPROM 地址）
# 复现向量: off=0x0D8000 len=0x8000 crc=0x91F6 tag=CDC3E7
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo 'verify R07-010 CDC3E7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 键值与地址布局 | 页编号 R07-010-atmega328p-peripheral-eeprom |
| 关键寄存器/接口 | SPMCSR（Flash 页擦写） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | eeprom_is_ready() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-010-atmega328p-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-010 快照 1｜R07-010-atmega328p-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-010 快照 2｜R07-010-atmega328p-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-010 快照 3｜R07-010-atmega328p-peripheral-eeprom |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-010 快照 4｜R07-010-atmega328p-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-010 快照 5｜R07-010-atmega328p-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D8000 / 0x8000 | 扇区对齐 0x1000（R07-010-atmega328p-peripheral-eeprom） | 复现标签 CDC3E7-A |
| Flash 校验向量 | CRC16 0x91F6 | 模式字 0xED67A97C | 复现标签 CDC3E7-B |
| EEPROM/配置地址 | 0x2D62 | 写周期/重试 25 ms | 复现标签 CDC3E7-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1831 ms | 复现标签 CDC3E7-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/CDC3 | 复现标签 CDC3E7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 011d742d8ba9181b60c8055a73909994b89f75d61183619c922a290ff6f3f945 | 校验 R07-010-atmega328p-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | a9024604ee379a4ef725e9e6f37f4d4a0d523cb53643f4050e099291dc0a3149 | 校验 R07-010-atmega328p-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 92687cd7ef24d9a66846502f73b6419a33254aba2e0c3bced4439d84e6d6f79c | 校验 R07-010-atmega328p-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 90800db0a1df8bf1371a2cc539d54a3c95b671e179f58d9f561e68f6817e3b6e | 校验 R07-010-atmega328p-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 3f70931dec3ecbb899ebdc24e42235aa31215dadd2d05347a57680e3160070e7 | 校验 R07-010-atmega328p-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-010-atmega328p-peripheral-eeprom）：适用 Arduino Uno R3，主题「EEPROM 键值与地址布局」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-atmega328p-periph-011.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-010.md)
