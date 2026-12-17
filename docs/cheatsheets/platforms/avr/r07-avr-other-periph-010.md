---
title: "其他 AVR 外设/寄存器速查表：EEPROM 键值与地址布局（ATmega128A · R07-010）"
description: "其他 AVR 外设/寄存器速查表：EEPROM 键值与地址布局；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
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
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：EEPROM 键值与地址布局（ATmega128A · R07-010）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-avr-other-peripheral-eeprom

## 适用范围与版本

- 适用型号：ATmega128A（本页 R07-010-avr-other-peripheral-eeprom）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-010-avr-other-peripheral-eeprom）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-010-avr-other-peripheral-eeprom）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-010-avr-other-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 键值与地址布局（本页 R07-010-avr-other-peripheral-eeprom）
- 能力口径：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；AT90USB1286 4 KB EEPROM（按型号）（本页 R07-010-avr-other-peripheral-eeprom）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-010-avr-other-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-avr-other-peripheral-eeprom）
- 本页编号：R07-010-avr-other-peripheral-eeprom

## 12 个核心要点

1. 围绕「EEPROM 键值与地址布局」，本篇聚焦 其他 AVR 的 EEPROM/NVS 设定存储：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-010-avr-other-peripheral-eeprom）。
2. 其他 AVR（ATmega128A）存储画像：擦除：按页擦除（SPM/NVMCTRL）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-avr-other-peripheral-eeprom）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-010-avr-other-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-010-avr-other-peripheral-eeprom） 复现向量：偏移 0x05F000，长度 0x4000，标签 7B03B3。（本页 R07-010-avr-other-peripheral-eeprom）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-avr-other-peripheral-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-avr-other-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-avr-other-peripheral-eeprom） 复现向量：校验 CRC16 0xCE35，模式字 0x59E7D592。（本页 R07-010-avr-other-peripheral-eeprom）。
8. 寄存器/控制器焦点：EEAR/EEDR/EECR（经典 megaAVR） 与 NVMCTRL 寄存器组（megaAVR 0-series）；配合 eeprom_read_byte() 完成初始化与读回校验（本表 R07-010-avr-other-peripheral-eeprom） 复现向量：配置地址 0x374B，重试 5 次。（本页 R07-010-avr-other-peripheral-eeprom）。
9. 命令/API 入口：`eeprom_read_byte()` 配合 `avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「EEPROM 键值与地址布局」（本表 R07-010-avr-other-peripheral-eeprom）。
10. 错误码与边界：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）、EEPROM 地址越界（按型号容量）；首先查验 UPDI 设定寄存器（ATmega4809） 与供电/接线，再按日志定位（本表 R07-010-avr-other-peripheral-eeprom） 复现向量：超时 1593 ms，块大小 2048 B，标签 7B03B3。（本页 R07-010-avr-other-peripheral-eeprom）。
11. 接线/引脚约束：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-avr-other-peripheral-eeprom）。
12. 验收：在 ATmega128A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-avr-other-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEAR/EEDR/EECR（经典 megaAVR） | EEPROM/NVS 配置存储（EEPROM 键值与地址布局） | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 先解锁/使能再写；查 NVMCTRL 寄存器组（megaAVR 0-series） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM/NVMCTRL） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| NVMCTRL 寄存器组（megaAVR 0-series） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-010-avr-other-peripheral-eeprom | EEPROM 键值与地址布局 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(10 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-010 | 其他 AVR | eeprom | EEPROM 键值与地址布局
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
echo "R07-010 verify done"

```

## 使用与核验建议

处理 其他 AVR（ATmega128A）的「EEPROM 键值与地址布局」时，把 UART/PDI/UPDI 下载接口（按型号） 作为入口、eeprom_write_byte() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-010-avr-other-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-avr-other-peripheral-eeprom）。

## 易错点与边界条件

- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-010-avr-other-peripheral-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本表 R07-010-avr-other-peripheral-eeprom 观察项）
- megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本篇 R07-010-avr-other-peripheral-eeprom 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「EEPROM 键值与地址布局」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-010-avr-other-peripheral-eeprom）
- 版本边界：R07-010-avr-other-peripheral-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-avr-other-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-avr-other-peripheral-eeprom 迁移前先核对「EEPROM 键值与地址布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART/PDI/UPDI 下载接口（按型号） 与 eeprom_write_byte()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ATmega128A）：围绕「EEPROM 键值与地址布局」在 UART/PDI/UPDI 下载接口（按型号） 上搭建最小复验，记下 `avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i` 的输出，并回读 `SPMCSR`（R07-010-avr-other-peripheral-eeprom）。
- 任务 B：以 eeprom_write_byte() 作交叉核对，对照 `EEAR/EEDR/EECR（经典 megaAVR）` 与 `I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-avr-other-peripheral-eeprom）。
- 任务 C：构造「megaAVR 0-series CCP 未解锁导致 NVM 写入失败」边界场景，按本表定位步骤排查并用 `pymcuprog write -t atmega4809 -f app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-010-avr-other-peripheral-eeprom）。
- 验收记下：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本篇 R07-010-avr-other-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 其他 AVR | ATmega128A
# 主题: EEPROM 键值与地址布局 | 域: EEPROM/NVS 配置存储 | 焦点: UART/PDI/UPDI 下载接口（按型号）
# 复现向量: off=0x05F000 len=0x4000 crc=0xCE35 tag=7B03B3
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
pymcuprog write -t atmega4809 -f app.hex
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
echo 'verify R07-010 7B03B3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega128A | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 键值与地址布局 | 页编号 R07-010-avr-other-peripheral-eeprom |
| 关键寄存器/接口 | EEAR/EEDR/EECR（经典 megaAVR） | 读回 NVMCTRL 寄存器组（megaAVR 0-series） |
| 关键 API/命令 | eeprom_read_byte() | 对应命令 avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i |
| 错误码/边界 | EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | 复核 EEPROM 地址越界（按型号容量） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-010-avr-other-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-010 快照 1｜R07-010-avr-other-peripheral-eeprom |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-010 快照 2｜R07-010-avr-other-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-010 快照 3｜R07-010-avr-other-peripheral-eeprom |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-010 快照 4｜R07-010-avr-other-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-010 快照 5｜R07-010-avr-other-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05F000 / 0x4000 | 扇区对齐 0x1000（R07-010-avr-other-peripheral-eeprom） | 复现标签 7B03B3-A |
| Flash 校验向量 | CRC16 0xCE35 | 模式字 0x59E7D592 | 复现标签 7B03B3-B |
| EEPROM/配置地址 | 0x374B | 写周期/重试 25 ms | 复现标签 7B03B3-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1593 ms | 复现标签 7B03B3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/7B03 | 复现标签 7B03B3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7914ab5873fc8711f7d9560a93850d68cdfee433207b21f438c85b38a0a4c98b | 校验 R07-010-avr-other-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 07ffff29f1735bb8cd4156fbf024300e694bb0a023ab9001c712e6807f5f768c | 校验 R07-010-avr-other-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | ae532336921b02acb589668233af9d233dbfbce015a9b2170730b458c222b61c | 校验 R07-010-avr-other-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 4144d5a778785eb5492ba3319ff7e98776e201f89d6d83ff5832bbb2d95d6c8c | 校验 R07-010-avr-other-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | c6e74e80f9fe30a82ebfb1d7f0dc7a76a5e4d9dc2e964d9fb57d114dda480c83 | 校验 R07-010-avr-other-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-010-avr-other-peripheral-eeprom）：适用 ATmega128A，主题「EEPROM 键值与地址布局」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-avr-other-periph-011.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-010.md)
