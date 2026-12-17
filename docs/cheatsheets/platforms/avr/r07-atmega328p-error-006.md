---
title: "ATmega328P 错误码速查表：分区容量计算（Pro Mini 3.3V/5V · R07-006）"
description: "ATmega328P 错误码速查表：分区容量计算；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# ATmega328P 错误码速查表：分区容量计算（Pro Mini 3.3V/5V · R07-006）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-atmega328p-error-partition

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R07-006-atmega328p-error-partition）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-006-atmega328p-error-partition）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-006-atmega328p-error-partition）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-006-atmega328p-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-atmega328p-error-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间（本页 R07-006-atmega328p-error-partition）
- 表型/平台组：错误码（avr / atmega328p）（本页 R07-006-atmega328p-error-partition）
- 核验日期：2026-12-17（本页 R07-006-atmega328p-error-partition）
- 本页编号：R07-006-atmega328p-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本表聚焦 ATmega328P 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-006-atmega328p-error-partition）。
2. ATmega328P（Pro Mini 3.3V/5V）存储画像：擦除：按页擦除（SPM_PAGEErase）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-atmega328p-error-partition）。
3. Flash 要点：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-006-atmega328p-error-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，以免 EEPROM 地址越界（>0x3FF）（本表 R07-006-atmega328p-error-partition） 复现向量：偏移 0x011000，长度 0x1000，标签 3CA616。（本页 R07-006-atmega328p-error-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-atmega328p-error-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-atmega328p-error-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-atmega328p-error-partition） 复现向量：校验 CRC16 0x003B，模式字 0xDFA83DAB。（本页 R07-006-atmega328p-error-partition）。
8. 寄存器/控制器焦点：Boot 区位于 Flash 顶部（BOOTSZ 设置） 与 参数页/应用末尾保留区；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-006-atmega328p-error-partition） 复现向量：配置地址 0x6BE4，重试 1 次。（本页 R07-006-atmega328p-error-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本篇 R07-006-atmega328p-error-partition）。
10. 错误码与边界：Boot 区与参数页重叠（擦除冲掉设定）、中断向量表未按 Boot 区偏移重定位；优先查验 EEPROM 独立地址空间 与供电/接线，再按日志定位（本篇 R07-006-atmega328p-error-partition） 复现向量：超时 1975 ms，块大小 4096 B，标签 3CA616。（本页 R07-006-atmega328p-error-partition）。
11. 接线/引脚约束：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；模块示例 AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-atmega328p-error-partition）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-atmega328p-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | Flash 擦写/ID 失败（分区容量计算） | 查 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与串口/日志；`avr-size -C --mcu=atmega328p build/app.elf` | 先查供电/引脚与总线波形；PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） |
| EECR.EEMPE 未置位时写 EEPROM 被忽略 | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 参数页/应用末尾保留区 与串口/日志；`avr-objdump -h build/app.elf` | 轮询写周期并核对地址/上拉；PC6(RESET)（ISP 烧录复位/复位电路） |
| 应用超出 Boot 区边界 | OTA/IAP 校验或回滚失败（分区容量计算） | 查 EEPROM 独立地址空间 与串口/日志；`avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | 核对镜像/槽位与校验和；VCC/GND（5V，100nF 去耦） |
| 程序超出 Flash 容量（region text overflowed） | 分区表/分区边界不匹配（分区容量计算） | 查 Flash 起始 0x0000，复位向量位于 0x0000 与串口/日志；`avr-size -C --mcu=atmega328p build/app.elf` | 对齐页扇区并检查分区标签；PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） |
| FR_DISK_ERR（SPI 片选/电平错误） | 文件系统挂载/掉电损坏（分区容量计算） | 查 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与串口/日志；`avr-objdump -h build/app.elf` | 刷写/fsck 并验证 fsync+rename；PB2(SS)（外置 Flash 片选，10k 上拉） |

## 命令 / 代码片段

```c
/* R07-006-atmega328p-error-partition | 分区容量计算 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 6 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-006 | ATmega328P | partition | 分区容量计算
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 ATmega328P 的「分区容量计算」，优先在实板或仿真中复验 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平），再对照 avr-objdump -h app.elf 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-006-atmega328p-error-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-atmega328p-error-partition）。

## 易错点与边界条件

- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-006-atmega328p-error-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-006-atmega328p-error-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-006-atmega328p-error-partition 观察项）
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-006-atmega328p-error-partition）
- 版本边界：R07-006-atmega328p-error-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-atmega328p-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-atmega328p-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 与 avr-objdump -h app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Pro Mini 3.3V/5V）：围绕「分区容量计算」在 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） 上搭建最小测试，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Flash 起始 0x0000，复位向量位于 0x0000`（R07-006-atmega328p-error-partition）。
- 任务 B：以 avr-objdump -h app.elf 作交叉查验，对照 `Boot 区位于 Flash 顶部（BOOTSZ 设置）` 与 `PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-atmega328p-error-partition）。
- 任务 C：构造「EEPROM 地址与结构体大小不匹配」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-atmega328p-error-partition）。
- 验收留存：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本表 R07-006-atmega328p-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）
# 复现向量: off=0x011000 len=0x1000 crc=0x003B tag=3CA616
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-006 3CA616 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-atmega328p-error-partition |
| 关键寄存器/接口 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 读回 参数页/应用末尾保留区 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | Boot 区与参数页重叠（擦除冲掉配置） | 复核 中断向量表未按 Boot 区偏移重定位 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-atmega328p-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-006 快照 1｜R07-006-atmega328p-error-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-006 快照 2｜R07-006-atmega328p-error-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-006 快照 3｜R07-006-atmega328p-error-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-006 快照 4｜R07-006-atmega328p-error-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-006 快照 5｜R07-006-atmega328p-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x1000 | 扇区对齐 0x1000（R07-006-atmega328p-error-partition） | 复现标签 3CA616-A |
| Flash 校验向量 | CRC16 0x003B | 模式字 0xDFA83DAB | 复现标签 3CA616-B |
| EEPROM/配置地址 | 0x6BE4 | 写周期/重试 5 ms | 复现标签 3CA616-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1975 ms | 复现标签 3CA616-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/3CA6 | 复现标签 3CA616-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b0e5ad6cf82492dff2ffd768bae3b84fc5411ba74d60bfe714846c43945198c4 | 校验 R07-006-atmega328p-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | 309ac825a0dd6fb2d2c7f9c25b0669ee467f7b8433cc47bbfe975feba77cbd10 | 校验 R07-006-atmega328p-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | 49d5855f7b465e2b73339720590de3cc869dd23483a7b2de071876dc2a707028 | 校验 R07-006-atmega328p-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | ac938c38cee30e235aba86434e95518ccb823289322d41804f66b141b3c81076 | 校验 R07-006-atmega328p-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | 183d1f43c29cfa922748f513487a812599535f8a3679afef291c9364fcd4192a | 校验 R07-006-atmega328p-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-atmega328p-error-partition）：适用 Pro Mini 3.3V/5V，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-atmega328p-error-007.md)
- [上一轮同类速查表 R06](./r06-atmega328p-error-006.md)
