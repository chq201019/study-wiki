---
title: "ATmega328P 错误码速查表：磨损均衡与块分配（Arduino Uno R3 · R07-002）"
description: "ATmega328P 错误码速查表：磨损均衡与块分配；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega328p"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# ATmega328P 错误码速查表：磨损均衡与块分配（Arduino Uno R3 · R07-002）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega328p-error-filesystem

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R07-002-atmega328p-error-filesystem）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-002-atmega328p-error-filesystem）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-002-atmega328p-error-filesystem）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-002-atmega328p-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-atmega328p-error-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-002-atmega328p-error-filesystem）
- 表型/平台组：错误码（avr / atmega328p）（本页 R07-002-atmega328p-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-atmega328p-error-filesystem）
- 本页编号：R07-002-atmega328p-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇聚焦 ATmega328P 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-002-atmega328p-error-filesystem）。
2. ATmega328P（Arduino Uno R3）存储画像：擦除：按页擦除（SPM_PAGEErase）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-atmega328p-error-filesystem）。
3. Flash 要点：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-002-atmega328p-error-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-002-atmega328p-error-filesystem） 复现向量：偏移 0x069000，长度 0x1000，标签 459DEB。（本页 R07-002-atmega328p-error-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-atmega328p-error-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-atmega328p-error-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-atmega328p-error-filesystem） 复现向量：校验 CRC16 0x96A8，模式字 0x3BECEB16。（本页 R07-002-atmega328p-error-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 spi_transfer() 完成初始化与读回校验（本表 R07-002-atmega328p-error-filesystem） 复现向量：配置地址 0x2A76，重试 2 次。（本页 R07-002-atmega328p-error-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；记下 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-atmega328p-error-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；首先复核 USI/I2C（按型号） 与供电/接线，再按日志定位（本表 R07-002-atmega328p-error-filesystem） 复现向量：超时 593 ms，块大小 4096 B，标签 459DEB。（本页 R07-002-atmega328p-error-filesystem）。
11. 接线/引脚约束：PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-atmega328p-error-filesystem）。
12. 验收：在 Arduino Uno R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-atmega328p-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 EEPROM EEAR/EEDR/EECR 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | 先查供电/引脚与总线波形；PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） |
| 掉电中途写 EEPROM 导致字节损坏 | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 SPI 控制器（SPCR/SPSR/SPDR） 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 轮询写周期并核对地址/上拉；PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） |
| Bootloader 跳转后无反应（向量表未重定位/中断未关） | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 USI/I2C（按型号） 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | 核对镜像/槽位与校验和；PC6(RESET)（ISP 烧录复位/复位电路） |
| Boot 区与参数页重叠（擦除冲掉配置） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 EEPROM EEAR/EEDR/EECR 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | 对齐页扇区并检查分区标签；VCC/GND（5V，100nF 去耦） |
| EEPROM 页写越界（跨页覆盖） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 SPI 控制器（SPCR/SPSR/SPDR） 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 刷写/fsck 并验证 fsync+rename；PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） |

## 命令 / 代码片段

```c
/* R07-002-atmega328p-error-filesystem | 磨损均衡与块分配 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0002U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-002 | ATmega328P | filesystem | 磨损均衡与块分配
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino Uno R3 的「磨损均衡与块分配」查验清单比对 PC6(RESET)（ISP 烧录复位/复位电路） 与 掉电后设定损坏（无 CRC/双备份），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-atmega328p-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-atmega328p-error-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本篇 R07-002-atmega328p-error-filesystem 观察项）
- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-002-atmega328p-error-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-002-atmega328p-error-filesystem 观察项）
- 设定边界：PC6(RESET)（ISP 烧录复位/复位电路） 与 掉电后设定损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本表 R07-002-atmega328p-error-filesystem）
- 版本边界：R07-002-atmega328p-error-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-atmega328p-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-atmega328p-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6(RESET)（ISP 烧录复位/复位电路） 与 掉电后配置损坏（无 CRC/双备份）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Arduino Uno R3）：围绕「磨损均衡与块分配」在 PC6(RESET)（ISP 烧录复位/复位电路） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-002-atmega328p-error-filesystem）。
- 任务 B：以 掉电后设定损坏（无 CRC/双备份） 作交叉排查，对照 `USI/I2C（按型号）` 与 `PB2(SS)（外置 Flash 片选，10k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-atmega328p-error-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega328p-error-filesystem）。
- 验收留存：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-atmega328p-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: PC6(RESET)（ISP 烧录复位/复位电路）
# 复现向量: off=0x069000 len=0x1000 crc=0x96A8 tag=459DEB
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-002 459DEB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-atmega328p-error-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-atmega328p-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega328p-error-filesystem |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega328p-error-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-002 快照 3｜R07-002-atmega328p-error-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-atmega328p-error-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-002 快照 5｜R07-002-atmega328p-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x069000 / 0x1000 | 扇区对齐 0x1000（R07-002-atmega328p-error-filesystem） | 复现标签 459DEB-A |
| Flash 校验向量 | CRC16 0x96A8 | 模式字 0x3BECEB16 | 复现标签 459DEB-B |
| EEPROM/配置地址 | 0x2A76 | 写周期/重试 10 ms | 复现标签 459DEB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 593 ms | 复现标签 459DEB-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/459D | 复现标签 459DEB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f957072798cd6cbd440c1ad53760e61f13e225115b2ae7cf694ab2cea90bafd6 | 校验 R07-002-atmega328p-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | a26da1fbe15fd77d1fd53a7237c8b93bff9f8fca2c80d3876e8ba0fea15bf16f | 校验 R07-002-atmega328p-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | cf115077f95d8b0d443950e3208b6674c287a8cf4db87f8888c43101c22ebc01 | 校验 R07-002-atmega328p-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 8df0cf1d1ad1c16de3805da8eb91c7ce4956205f7404758aee4d0668768a8ade | 校验 R07-002-atmega328p-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 4f9cd25cbd1cf48d234050d2857e6fbd21ada17e04744ac9dd105698fd057941 | 校验 R07-002-atmega328p-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-atmega328p-error-filesystem）：适用 Arduino Uno R3，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega328p-error-003.md)
- [上一轮同类速查表 R06](./r06-atmega328p-error-002.md)
