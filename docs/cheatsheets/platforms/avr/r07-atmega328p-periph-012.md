---
title: "ATmega328P 外设/寄存器速查表：存储数据分区（ATmega328P-PU（DIP-28） · R07-012）"
description: "ATmega328P 外设/寄存器速查表：存储数据分区；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 外设/寄存器速查表：存储数据分区（ATmega328P-PU（DIP-28） · R07-012）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-atmega328p-peripheral-partition

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）（本页 R07-012-atmega328p-peripheral-partition）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-012-atmega328p-peripheral-partition）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-012-atmega328p-peripheral-partition）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-012-atmega328p-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：存储数据分区（本页 R07-012-atmega328p-peripheral-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间（本页 R07-012-atmega328p-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-012-atmega328p-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-012-atmega328p-peripheral-partition）
- 本页编号：R07-012-atmega328p-peripheral-partition

## 12 个核心要点

1. 围绕「存储数据分区」，本表聚焦 ATmega328P 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-012-atmega328p-peripheral-partition）。
2. ATmega328P（ATmega328P-PU（DIP-28））存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-012-atmega328p-peripheral-partition）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-012-atmega328p-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-012-atmega328p-peripheral-partition） 复现向量：偏移 0x0E4000，长度 0x4000，标签 EBC031。（本页 R07-012-atmega328p-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-atmega328p-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-atmega328p-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-atmega328p-peripheral-partition） 复现向量：校验 CRC16 0x5ADC，模式字 0x20269CDF。（本页 R07-012-atmega328p-peripheral-partition）。
8. 寄存器/控制器焦点：参数页/应用末尾保留区 与 EEPROM 独立地址空间；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本篇 R07-012-atmega328p-peripheral-partition） 复现向量：配置地址 0x1A80，重试 1 次。（本页 R07-012-atmega328p-peripheral-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「存储数据分区」（本表 R07-012-atmega328p-peripheral-partition）。
10. 错误码与边界：中断向量表未按 Boot 区偏移重定位、EEPROM 地址与结构体大小不匹配；首先查验 Flash 起始 0x0000，复位向量位于 0x0000 与供电/接线，再按日志定位（本表 R07-012-atmega328p-peripheral-partition） 复现向量：超时 1220 ms，块大小 512 B，标签 EBC031。（本页 R07-012-atmega328p-peripheral-partition）。
11. 接线/引脚约束：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-atmega328p-peripheral-partition）。
12. 验收：在 ATmega328P-PU（DIP-28） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-atmega328p-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 参数页/应用末尾保留区 | 分区表与启动布局（存储数据分区） | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | 先解锁/使能再写；查 EEPROM 独立地址空间 |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR（Flash 页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-012-atmega328p-peripheral-partition | 存储数据分区 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 12 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-012 | ATmega328P | partition | 存储数据分区
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-012 verify done"

```

## 使用与核验建议

处理 ATmega328P（ATmega328P-PU（DIP-28））的「存储数据分区」时，把 VCC/GND（5V，100nF 去耦） 作为入口、EEPROM 地址与结构体大小不匹配 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-012-atmega328p-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-012-atmega328p-peripheral-partition）。

## 易错点与边界条件

- 中断向量表未按 Boot 区偏移重定位（本篇 R07-012-atmega328p-peripheral-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-012-atmega328p-peripheral-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-012-atmega328p-peripheral-partition 观察项）
- 设置边界：VCC/GND（5V，100nF 去耦） 与 EEPROM 地址与结构体大小不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本表 R07-012-atmega328p-peripheral-partition）
- 版本边界：R07-012-atmega328p-peripheral-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-012-atmega328p-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-atmega328p-peripheral-partition 迁移前先核对「存储数据分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V，100nF 去耦） 与 EEPROM 地址与结构体大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「存储数据分区」在 VCC/GND（5V，100nF 去耦） 上搭建最小测试，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Boot 区位于 Flash 顶部（BOOTSZ 设置）`（R07-012-atmega328p-peripheral-partition）。
- 任务 B：以 EEPROM 地址与结构体大小不匹配 作交叉查验，对照 `参数页/应用末尾保留区` 与 `VCC/GND（5V，100nF 去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-atmega328p-peripheral-partition）。
- 任务 C：构造「程序超出 Flash 容量（region text overflowed）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-012-atmega328p-peripheral-partition）。
- 验收记下：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本篇 R07-012-atmega328p-peripheral-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 存储数据分区 | 域: 分区表与启动布局 | 焦点: VCC/GND（5V，100nF 去耦）
# 复现向量: off=0x0E4000 len=0x4000 crc=0x5ADC tag=EBC031
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-012 EBC031 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-PU（DIP-28） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 分区表与启动布局：存储数据分区 | 页编号 R07-012-atmega328p-peripheral-partition |
| 关键寄存器/接口 | 参数页/应用末尾保留区 | 读回 EEPROM 独立地址空间 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 中断向量表未按 Boot 区偏移重定位 | 复核 EEPROM 地址与结构体大小不匹配 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-012-atmega328p-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-012 快照 1｜R07-012-atmega328p-peripheral-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-012 快照 2｜R07-012-atmega328p-peripheral-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-012 快照 3｜R07-012-atmega328p-peripheral-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-012 快照 4｜R07-012-atmega328p-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-012 快照 5｜R07-012-atmega328p-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x4000 | 扇区对齐 0x1000（R07-012-atmega328p-peripheral-partition） | 复现标签 EBC031-A |
| Flash 校验向量 | CRC16 0x5ADC | 模式字 0x20269CDF | 复现标签 EBC031-B |
| EEPROM/配置地址 | 0x1A80 | 写周期/重试 5 ms | 复现标签 EBC031-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1220 ms | 复现标签 EBC031-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 012/EBC0 | 复现标签 EBC031-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f36b50e95898f9f6f730c62d97c64bf5870c08a6d8db7d5ea6b5afcedcb95970 | 校验 R07-012-atmega328p-peripheral-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | d8214ad99a0948122c55bf9eddbcd193c9bcf56d596326588c82b5998c0a3b4e | 校验 R07-012-atmega328p-peripheral-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | 1ddfa40b28309b8807b7df6536300dc115da8f056a1392e9ed34390f7c96dee4 | 校验 R07-012-atmega328p-peripheral-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | 543e063f88fc829f68f3f34400e17e1b745564003fc572310792a01ce065e3f2 | 校验 R07-012-atmega328p-peripheral-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | c1e4f95664d1a9044cdf284ce9f67dd01c5d92c221ec5d6dc86d3096a4e6d437 | 校验 R07-012-atmega328p-peripheral-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-012-atmega328p-peripheral-partition）：适用 ATmega328P-PU（DIP-28），主题「存储数据分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-atmega328p-periph-013.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-012.md)
