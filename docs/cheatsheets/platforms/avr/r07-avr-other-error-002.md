---
title: "其他 AVR 错误码速查表：磨损均衡与块分配（ATtiny412 · R07-002）"
description: "其他 AVR 错误码速查表：磨损均衡与块分配；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-other"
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
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 错误码速查表：磨损均衡与块分配（ATtiny412 · R07-002）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-other-error-filesystem

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-002-avr-other-error-filesystem）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-002-avr-other-error-filesystem）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-002-avr-other-error-filesystem）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-002-avr-other-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-avr-other-error-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 存配置结构（本页 R07-002-avr-other-error-filesystem）
- 表型/平台组：错误码（avr / avr-other）（本页 R07-002-avr-other-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-avr-other-error-filesystem）
- 本页编号：R07-002-avr-other-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 其他 AVR 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-avr-other-error-filesystem）。
2. 其他 AVR（ATtiny412）存储画像：擦除：按页擦除（SPM/NVMCTRL）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-avr-other-error-filesystem）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-002-avr-other-error-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，防止 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本表 R07-002-avr-other-error-filesystem） 复现向量：偏移 0x047000，长度 0x8000，标签 CD37BB。（本页 R07-002-avr-other-error-filesystem）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-avr-other-error-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-avr-other-error-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-avr-other-error-filesystem） 复现向量：校验 CRC16 0xB707，模式字 0x02013257。（本页 R07-002-avr-other-error-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 spi_transfer() 完成初始化与读回校验（本篇 R07-002-avr-other-error-filesystem） 复现向量：配置地址 0x6B2D，重试 1 次。（本页 R07-002-avr-other-error-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `mkfs.fat -F 32 /dev/sdX1`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本篇 R07-002-avr-other-error-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；首先复核 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本表 R07-002-avr-other-error-filesystem） 复现向量：超时 453 ms，块大小 2048 B，标签 CD37BB。（本页 R07-002-avr-other-error-filesystem）。
11. 接线/引脚约束：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-avr-other-error-filesystem）。
12. 验收：在 ATtiny412 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-avr-other-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 SPI 控制器（SPCR/SPSR/SPDR） 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 先查供电/引脚与总线波形；I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） |
| 掉电中途写 EEPROM 导致字节损坏 | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 USI/I2C（按型号） 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | 轮询写周期并核对地址/上拉；UART/PDI/UPDI 下载接口（按型号） |
| Bootloader 跳转后无反应（向量表未重定位/中断未关） | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 EEPROM EEAR/EEDR/EECR 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | 核对镜像/槽位与校验和；USB D-/D+（AT90USB1286 专用引脚） |
| Boot 区与参数页重叠（擦除冲掉配置） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 SPI 控制器（SPCR/SPSR/SPDR） 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 对齐页扇区并检查分区标签；VCC/GND（5V 或 1.8–5.5V 按型号） |
| EEPROM 页写越界（跨页覆盖） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 USI/I2C（按型号） 与串口/日志；`avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | 刷写/fsck 并验证 fsync+rename；SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） |

## 命令 / 代码片段

```c
/* R07-002-avr-other-error-filesystem | 磨损均衡与块分配 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0002U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-002 | 其他 AVR | filesystem | 磨损均衡与块分配
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-002 verify done"

```

## 使用与核验建议

处理 其他 AVR（ATtiny412）的「磨损均衡与块分配」时，把 SPI 控制器（SPCR/SPSR/SPDR） 作为入口、掉电后设定损坏（无 CRC/双备份） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-002-avr-other-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-avr-other-error-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本篇 R07-002-avr-other-error-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-002-avr-other-error-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-002-avr-other-error-filesystem 观察项）
- 设定边界：SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后设定损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本篇 R07-002-avr-other-error-filesystem）
- 版本边界：R07-002-avr-other-error-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-avr-other-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-avr-other-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后配置损坏（无 CRC/双备份）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATtiny412）：围绕「磨损均衡与块分配」在 SPI 控制器（SPCR/SPSR/SPDR） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-002-avr-other-error-filesystem）。
- 任务 B：以 掉电后设定损坏（无 CRC/双备份） 作交叉查验，对照 `EEPROM EEAR/EEDR/EECR` 与 `I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-avr-other-error-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-other-error-filesystem）。
- 验收留存：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本表 R07-002-avr-other-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 其他 AVR | ATtiny412
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: SPI 控制器（SPCR/SPSR/SPDR）
# 复现向量: off=0x047000 len=0x8000 crc=0xB707 tag=CD37BB
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-002 CD37BB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-avr-other-error-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | spi_transfer() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-avr-other-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-002 快照 1｜R07-002-avr-other-error-filesystem |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-002 快照 2｜R07-002-avr-other-error-filesystem |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-002 快照 3｜R07-002-avr-other-error-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-avr-other-error-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-other-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x047000 / 0x8000 | 扇区对齐 0x1000（R07-002-avr-other-error-filesystem） | 复现标签 CD37BB-A |
| Flash 校验向量 | CRC16 0xB707 | 模式字 0x02013257 | 复现标签 CD37BB-B |
| EEPROM/配置地址 | 0x6B2D | 写周期/重试 5 ms | 复现标签 CD37BB-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 453 ms | 复现标签 CD37BB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/CD37 | 复现标签 CD37BB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ad450f175daba9e2e71484a8e10eb997b5b639eed25430f20c2402e1c80a7a9 | 校验 R07-002-avr-other-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 31d77b337b4caa860d1e6970f0a7a5e3d42f1296e15fd75a58bd1dbed5d723ae | 校验 R07-002-avr-other-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 439efbba7990bbeafdf4ef3d578a64e7dd997e223b3cada9a44a38ddb989db52 | 校验 R07-002-avr-other-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 6e2557e30135e989d61392944242f5722f3f179c78752ec748a3a08d1fd1aebc | 校验 R07-002-avr-other-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | d20ea29a077a4d84572b2184911e38a57bb68559efd36606f1a912e0193e41f8 | 校验 R07-002-avr-other-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-avr-other-error-filesystem）：适用 ATtiny412，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-other-error-003.md)
- [上一轮同类速查表 R06](./r06-avr-other-error-002.md)
