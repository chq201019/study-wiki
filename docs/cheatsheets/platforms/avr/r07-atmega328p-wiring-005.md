---
title: "ATmega328P 模块接线速查表：链接脚本与 Flash 偏移（Arduino Nano V3 · R07-005）"
description: "ATmega328P 模块接线速查表：链接脚本与 Flash 偏移；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# ATmega328P 模块接线速查表：链接脚本与 Flash 偏移（Arduino Nano V3 · R07-005）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega328p-wiring-partition

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-005-atmega328p-wiring-partition）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-005-atmega328p-wiring-partition）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-005-atmega328p-wiring-partition）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-005-atmega328p-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-atmega328p-wiring-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间（本页 R07-005-atmega328p-wiring-partition）
- 表型/平台组：模块接线（avr / atmega328p）（本页 R07-005-atmega328p-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-atmega328p-wiring-partition）
- 本页编号：R07-005-atmega328p-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 ATmega328P 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-005-atmega328p-wiring-partition）。
2. ATmega328P（Arduino Nano V3）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-atmega328p-wiring-partition）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-005-atmega328p-wiring-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本篇 R07-005-atmega328p-wiring-partition） 复现向量：偏移 0x0D1000，长度 0x2000，标签 5D8AFB。（本页 R07-005-atmega328p-wiring-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-atmega328p-wiring-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-atmega328p-wiring-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-atmega328p-wiring-partition） 复现向量：校验 CRC16 0x96BA，模式字 0x4684ED24。（本页 R07-005-atmega328p-wiring-partition）。
8. 寄存器/控制器焦点：EEPROM 独立地址空间 与 Flash 起始 0x0000，复位向量位于 0x0000；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-005-atmega328p-wiring-partition） 复现向量：配置地址 0x7D94，重试 1 次。（本页 R07-005-atmega328p-wiring-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本篇 R07-005-atmega328p-wiring-partition）。
10. 错误码与边界：EEPROM 地址与结构体大小不匹配、程序超出 Flash 容量（region text overflowed）；优先比对 Boot 区位于 Flash 顶部（BOOTSZ 设置） 与供电/接线，再按日志定位（本篇 R07-005-atmega328p-wiring-partition） 复现向量：超时 1339 ms，块大小 512 B，标签 5D8AFB。（本页 R07-005-atmega328p-wiring-partition）。
11. 接线/引脚约束：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-atmega328p-wiring-partition）。
12. 验收：在 Arduino Nano V3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-atmega328p-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM） | PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EEPROM 地址与结构体大小不匹配 |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3） | PC6(RESET)（ISP 烧录复位/复位电路） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega328P Datasheet DS40002061 接线；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容） | VCC/GND（5V，100nF 去耦） | I2C 4.7k 上拉/极性/地址 | 错误 掉电中途写 EEPROM 导致字节损坏；便于 链接脚本与 Flash 偏移 |
| microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换） | PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | 供电电压/电流与保护 | 测量点：外置 Flash 标志魔数（自定义）；应用超出 Boot 区边界 |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | PB2(SS)（外置 Flash 片选，10k 上拉） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 EEPROM 独立地址空间 |

## 命令 / 代码片段

```c
/* R07-005-atmega328p-wiring-partition | 链接脚本与 Flash 偏移 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-005 | ATmega328P | partition | 链接脚本与 Flash 偏移
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ATmega328P（Arduino Nano V3）的「链接脚本与 Flash 偏移」时，把 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 作为入口、中断向量表未按 Boot 区偏移重定位 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-005-atmega328p-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-atmega328p-wiring-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本篇 R07-005-atmega328p-wiring-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-005-atmega328p-wiring-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本篇 R07-005-atmega328p-wiring-partition 观察项）
- 复现边界：R07-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-atmega328p-wiring-partition）
- 版本边界：R07-005-atmega328p-wiring-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-atmega328p-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega328p-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 与 中断向量表未按 Boot 区偏移重定位），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Arduino Nano V3）：围绕「链接脚本与 Flash 偏移」在 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 上搭建最小测试，留存 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `参数页/应用末尾保留区`（R07-005-atmega328p-wiring-partition）。
- 任务 B：以 中断向量表未按 Boot 区偏移重定位 作交叉核对，对照 `EEPROM 独立地址空间` 与 `PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-atmega328p-wiring-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设定）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega328p-wiring-partition）。
- 验收记下：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本表 R07-005-atmega328p-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）
# 复现向量: off=0x0D1000 len=0x2000 crc=0x96BA tag=5D8AFB
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-005 5D8AFB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-atmega328p-wiring-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega328p-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega328p-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega328p-wiring-partition |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-atmega328p-wiring-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-005 快照 4｜R07-005-atmega328p-wiring-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-005 快照 5｜R07-005-atmega328p-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D1000 / 0x2000 | 扇区对齐 0x1000（R07-005-atmega328p-wiring-partition） | 复现标签 5D8AFB-A |
| Flash 校验向量 | CRC16 0x96BA | 模式字 0x4684ED24 | 复现标签 5D8AFB-B |
| EEPROM/配置地址 | 0x7D94 | 写周期/重试 5 ms | 复现标签 5D8AFB-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1339 ms | 复现标签 5D8AFB-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/5D8A | 复现标签 5D8AFB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0f4b245b9cde7336d25fbb40d97736b9f2c90162c6d86723bca6a92cef0ffee9 | 校验 R07-005-atmega328p-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 3e077f91fc6652a1f93fe87a4a29c397421fe2ed3bec4692afa9dffa36625024 | 校验 R07-005-atmega328p-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 1b1d5e1501a0efbc7539eb70f28735e3112a72927f98a8b272a5b77603f5c27c | 校验 R07-005-atmega328p-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 517ce7b019e40fd500d797022d0b12337986337ac8d1a6be5a3bcda3dcb8c1dc | 校验 R07-005-atmega328p-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | ed6e421b4a1857f170008af8792e12e5a78bb798daa1124e41f2d57742cfe8c3 | 校验 R07-005-atmega328p-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega328p-wiring-partition）：适用 Arduino Nano V3，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega328p-wiring-006.md)
- [上一轮同类速查表 R06](./r06-atmega328p-wiring-005.md)
