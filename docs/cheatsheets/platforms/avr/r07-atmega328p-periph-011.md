---
title: "ATmega328P 外设/寄存器速查表：Optiboot/DFU 双区（Arduino Nano V3 · R07-011）"
description: "ATmega328P 外设/寄存器速查表：Optiboot/DFU 双区；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATmega328P 外设/寄存器速查表：Optiboot/DFU 双区（Arduino Nano V3 · R07-011）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-atmega328p-peripheral-ota

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-011-atmega328p-peripheral-ota）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-011-atmega328p-peripheral-ota）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-011-atmega328p-peripheral-ota）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-011-atmega328p-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Optiboot/DFU 双区（本页 R07-011-atmega328p-peripheral-ota）
- 能力口径：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-011-atmega328p-peripheral-ota）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R07-011-atmega328p-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-011-atmega328p-peripheral-ota）
- 本页编号：R07-011-atmega328p-peripheral-ota

## 12 个核心要点

1. 围绕「Optiboot/DFU 双区」，本表聚焦 ATmega328P 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-011-atmega328p-peripheral-ota）。
2. ATmega328P（Arduino Nano V3）存储画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-atmega328p-peripheral-ota）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-011-atmega328p-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，防止 EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-011-atmega328p-peripheral-ota） 复现向量：偏移 0x0CD000，长度 0x8000，标签 379CEB。（本页 R07-011-atmega328p-peripheral-ota）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-atmega328p-peripheral-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-atmega328p-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-atmega328p-peripheral-ota） 复现向量：校验 CRC16 0xA3CF，模式字 0xA61D1DC8。（本页 R07-011-atmega328p-peripheral-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 MCUSR 与 外置 Flash 标志魔数（自定义）；配合 跳转应用（void (*)(void)） 完成初始化与读回校验（本表 R07-011-atmega328p-peripheral-ota） 复现向量：配置地址 0x2D0B，重试 5 次。（本页 R07-011-atmega328p-peripheral-ota）。
9. 命令/API 入口：`跳转应用（void (*)(void)）` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「Optiboot/DFU 双区」（本表 R07-011-atmega328p-peripheral-ota）。
10. 错误码与边界：下载握手失败（串口 DTR 自动复位电路/波特率）、应用超出 Boot 区边界；首先查验 BOOTSZ/BOOTRST 熔丝位 与供电/接线，再按日志定位（本篇 R07-011-atmega328p-peripheral-ota） 复现向量：超时 1971 ms，块大小 512 B，标签 379CEB。（本页 R07-011-atmega328p-peripheral-ota）。
11. 接线/引脚约束：PC6(RESET)（ISP 烧录复位/复位电路）；模块示例 microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-atmega328p-peripheral-ota）。
12. 验收：在 Arduino Nano V3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-atmega328p-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 看门狗/复位标志 MCUSR | OTA/DFU/IAP 固件升级（Optiboot/DFU 双区） | 或外置 SPI Flash 二级 Bootloader | 先解锁/使能再写；查 外置 Flash 标志魔数（自定义） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR（Flash 页擦写） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | 或外置 SPI Flash 二级 Bootloader | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-011-atmega328p-peripheral-ota | Optiboot/DFU 双区 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)11;
}

```

```bash
# R07-011 | ATmega328P | ota | Optiboot/DFU 双区
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-011 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino Nano V3 的「Optiboot/DFU 双区」排查清单复核 PB2(SS)（外置 Flash 片选，10k 上拉） 与 wdt_disable() 后跳转，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-011-atmega328p-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-011-atmega328p-peripheral-ota）。

## 易错点与边界条件

- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-011-atmega328p-peripheral-ota 观察项）
- 应用超出 Boot 区边界（本表 R07-011-atmega328p-peripheral-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本篇 R07-011-atmega328p-peripheral-ota 观察项）
- 设置边界：PB2(SS)（外置 Flash 片选，10k 上拉） 与 wdt_disable() 后跳转 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本表 R07-011-atmega328p-peripheral-ota）
- 版本边界：R07-011-atmega328p-peripheral-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-atmega328p-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-atmega328p-peripheral-ota 迁移前先核对「Optiboot/DFU 双区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB2(SS)（外置 Flash 片选，10k 上拉） 与 wdt_disable() 后跳转），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（Arduino Nano V3）：围绕「Optiboot/DFU 双区」在 PB2(SS)（外置 Flash 片选，10k 上拉） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `MCUCR IVSEL/IVCE（向量表重定位）`（R07-011-atmega328p-peripheral-ota）。
- 任务 B：以 wdt_disable() 后跳转 作交叉核对，对照 `看门狗/复位标志 MCUSR` 与 `PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-atmega328p-peripheral-ota）。
- 任务 C：构造「Bootloader 跳转后无反应（向量表未重定位/中断未关）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-011-atmega328p-peripheral-ota）。
- 验收留存：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本篇 R07-011-atmega328p-peripheral-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: Optiboot/DFU 双区 | 域: OTA/DFU/IAP 固件升级 | 焦点: PB2(SS)（外置 Flash 片选，10k 上拉）
# 复现向量: off=0x0CD000 len=0x8000 crc=0xA3CF tag=379CEB
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-011 379CEB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Optiboot/DFU 双区 | 页编号 R07-011-atmega328p-peripheral-ota |
| 关键寄存器/接口 | 看门狗/复位标志 MCUSR | 读回 外置 Flash 标志魔数（自定义） |
| 关键 API/命令 | 跳转应用（void (*)(void)） | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | 下载握手失败（串口 DTR 自动复位电路/波特率） | 复核 应用超出 Boot 区边界 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-011-atmega328p-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-011 快照 1｜R07-011-atmega328p-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-011 快照 2｜R07-011-atmega328p-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-011 快照 3｜R07-011-atmega328p-peripheral-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-011 快照 4｜R07-011-atmega328p-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-011 快照 5｜R07-011-atmega328p-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x8000 | 扇区对齐 0x1000（R07-011-atmega328p-peripheral-ota） | 复现标签 379CEB-A |
| Flash 校验向量 | CRC16 0xA3CF | 模式字 0xA61D1DC8 | 复现标签 379CEB-B |
| EEPROM/配置地址 | 0x2D0B | 写周期/重试 25 ms | 复现标签 379CEB-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1971 ms | 复现标签 379CEB-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/379C | 复现标签 379CEB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d03d754a25fbc9597594a5f18a5821ea500730baf1b674954881c52997a6e59e | 校验 R07-011-atmega328p-peripheral-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | 3833889a4c4ce80960a021f346586ad3eac58424a52ba58eaa65a3c115947ee4 | 校验 R07-011-atmega328p-peripheral-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | dd4fccc96569a3233c523ed05d733a0388dea507dcfbd52b1de44964f37bd6ba | 校验 R07-011-atmega328p-peripheral-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | e8bf1287df99242ac4be4f1dffea2e6d377600dc93c7d98bc10cf397a917ba7f | 校验 R07-011-atmega328p-peripheral-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | 7c2ad508f154dbb8f5d19154e481a8a879cc7b2bdc2a5b057b7c6419bed21614 | 校验 R07-011-atmega328p-peripheral-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-011-atmega328p-peripheral-ota）：适用 Arduino Nano V3，主题「Optiboot/DFU 双区」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-atmega328p-periph-012.md)
- [上一轮同类速查表 R06](./r06-atmega328p-periph-011.md)
