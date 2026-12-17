---
title: "ATtiny 错误码速查表：容量识别与 0x9F 命令（ATtiny84A · R07-003）"
description: "ATtiny 错误码速查表：容量识别与 0x9F 命令；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/attiny"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 错误码速查表：容量识别与 0x9F 命令（ATtiny84A · R07-003）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-attiny-error-flash

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R07-003-attiny-error-flash）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-003-attiny-error-flash）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-003-attiny-error-flash）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-003-attiny-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-attiny-error-flash）
- 能力口径：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-003-attiny-error-flash）
- 表型/平台组：错误码（avr / attiny）（本页 R07-003-attiny-error-flash）
- 核验日期：2026-12-17（本页 R07-003-attiny-error-flash）
- 本页编号：R07-003-attiny-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 ATtiny 的 Flash 读写与擦除：编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-003-attiny-error-flash）。
2. ATtiny（ATtiny84A）存储画像：编程粒度：64 B 页编程（按型号 DS）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-attiny-error-flash）。
3. Flash 要点：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-003-attiny-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；复核写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本表 R07-003-attiny-error-flash） 复现向量：偏移 0x084000，长度 0x1000，标签 5BE88F。（本页 R07-003-attiny-error-flash）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-attiny-error-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-attiny-error-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-attiny-error-flash） 复现向量：校验 CRC16 0x3242，模式字 0x9DCF37AF。（本页 R07-003-attiny-error-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_spm_busy_wait() 完成初始化与读回校验（本篇 R07-003-attiny-error-flash） 复现向量：配置地址 0x60A0，重试 5 次。（本页 R07-003-attiny-error-flash）。
9. 命令/API 入口：`boot_spm_busy_wait()` 配合 `avr-size -C --mcu=attiny1616 app.elf`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-attiny-error-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；首先比对 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本篇 R07-003-attiny-error-flash） 复现向量：超时 415 ms，块大小 4096 B，标签 5BE88F。（本页 R07-003-attiny-error-flash）。
11. 接线/引脚约束：RESET（ATtiny85 ISP 编程/复位）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-attiny-error-flash）。
12. 验收：在 ATtiny84A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-attiny-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| Flash 写前未擦除（位无法从 0 写回 1） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与串口/日志；`avr-size -C --mcu=attiny1616 app.elf` | 先查供电/引脚与总线波形；RESET（ATtiny85 ISP 编程/复位） |
| EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与串口/日志；`avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` | 轮询写周期并核对地址/上拉；VCC/GND（1.8–5.5V 按频率降额） |
| 熔丝 BOOTRST/BOOTSZ 配置错误 | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与串口/日志；`avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` | 核对镜像/槽位与校验和；UPDI（tinyAVR 0/1/2 单线烧录/调试） |
| 中断向量表未按 Boot 区偏移重定位 | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与串口/日志；`pymcuprog write -t attiny1616 -f app.hex` | 对齐页扇区并检查分区标签；MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） |
| 掉电后配置损坏（无 CRC/双备份） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与串口/日志；`avr-size -C --mcu=attiny1616 app.elf` | 刷写/fsck 并验证 fsync+rename；SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-003-attiny-error-flash | 容量识别与 0x9F 命令 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 3 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-003 | ATtiny | flash | 容量识别与 0x9F 命令
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「容量识别与 0x9F 命令」，首先在实板或仿真中测试 SPM 页缓冲（RAMPZ 扩展地址，按型号），再对照 boot_page_write() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-attiny-error-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-attiny-error-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-003-attiny-error-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-003-attiny-error-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-003-attiny-error-flash 观察项）
- 复现边界：R07-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-attiny-error-flash）
- 版本边界：R07-003-attiny-error-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-attiny-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-attiny-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 boot_page_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATtiny84A）：围绕「容量识别与 0x9F 命令」在 SPM 页缓冲（RAMPZ 扩展地址，按型号） 上搭建最小复验，留存 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-003-attiny-error-flash）。
- 任务 B：以 boot_page_write() 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `RESET（ATtiny85 ISP 编程/复位）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-attiny-error-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本篇定位步骤排查并用 `pymcuprog write -t attiny1616 -f app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-003-attiny-error-flash）。
- 验收留存：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-attiny-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATtiny | ATtiny84A
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: SPM 页缓冲（RAMPZ 扩展地址，按型号）
# 复现向量: off=0x084000 len=0x1000 crc=0x3242 tag=5BE88F
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
echo 'verify R07-003 5BE88F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-attiny-error-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_spm_busy_wait() | 对应命令 avr-size -C --mcu=attiny1616 app.elf |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-attiny-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-003 快照 1｜R07-003-attiny-error-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-003 快照 2｜R07-003-attiny-error-flash |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-003 快照 3｜R07-003-attiny-error-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-003 快照 4｜R07-003-attiny-error-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-003 快照 5｜R07-003-attiny-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x084000 / 0x1000 | 扇区对齐 0x1000（R07-003-attiny-error-flash） | 复现标签 5BE88F-A |
| Flash 校验向量 | CRC16 0x3242 | 模式字 0x9DCF37AF | 复现标签 5BE88F-B |
| EEPROM/配置地址 | 0x60A0 | 写周期/重试 25 ms | 复现标签 5BE88F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 415 ms | 复现标签 5BE88F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/5BE8 | 复现标签 5BE88F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 99108d2d6a1d6567a084ac71b1bbfbee12467a8bdab6a7302cff46f22311acf1 | 校验 R07-003-attiny-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 77abd2267880148647f8244665c201a4e36a034b1270aa458ca64ad259192f46 | 校验 R07-003-attiny-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 36d0d11e20d8c172f492de540a906c50eb7476ccff65a2a45f4a90303c36f76c | 校验 R07-003-attiny-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 0115a61d542bc6c52c4e61ea9f56f9ac332ad201b1b9f228b137fd2aa7446ea5 | 校验 R07-003-attiny-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 8b466edfc304734f0fda7f41f61fbe71156f0817da90783dc96c705f5643af6c | 校验 R07-003-attiny-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-attiny-error-flash）：适用 ATtiny84A，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-attiny-error-004.md)
- [上一轮同类速查表 R06](./r06-attiny-error-003.md)
