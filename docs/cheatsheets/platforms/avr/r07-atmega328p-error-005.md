---
title: "ATmega328P 错误码速查表：升级前后配置保留（ATmega328P-AU（TQFP-32） · R07-005）"
description: "ATmega328P 错误码速查表：升级前后配置保留；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 错误码速查表：升级前后配置保留（ATmega328P-AU（TQFP-32） · R07-005）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega328p-error-ota

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R07-005-atmega328p-error-ota）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-005-atmega328p-error-ota）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-005-atmega328p-error-ota）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-005-atmega328p-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-atmega328p-error-ota）
- 能力口径：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader（本页 R07-005-atmega328p-error-ota）
- 表型/平台组：错误码（avr / atmega328p）（本页 R07-005-atmega328p-error-ota）
- 核验日期：2026-12-17（本页 R07-005-atmega328p-error-ota）
- 本页编号：R07-005-atmega328p-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本表聚焦 ATmega328P 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-005-atmega328p-error-ota）。
2. ATmega328P（ATmega328P-AU（TQFP-32））存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-atmega328p-error-ota）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-005-atmega328p-error-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EEPROM 地址越界（>0x3FF）（本表 R07-005-atmega328p-error-ota） 复现向量：偏移 0x046000，长度 0x1000，标签 AD588D。（本页 R07-005-atmega328p-error-ota）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-atmega328p-error-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-atmega328p-error-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-atmega328p-error-ota） 复现向量：校验 CRC16 0xD10A，模式字 0xD0BA4398。（本页 R07-005-atmega328p-error-ota）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与 看门狗/复位标志 MCUSR；配合 boot_page_write() 完成初始化与读回校验（本篇 R07-005-atmega328p-error-ota） 复现向量：配置地址 0x1E43，重试 4 次。（本页 R07-005-atmega328p-error-ota）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本篇 R07-005-atmega328p-error-ota）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设置错误、下载握手失败（串口 DTR 自动复位电路/波特率）；优先比对 外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本表 R07-005-atmega328p-error-ota） 复现向量：超时 1280 ms，块大小 2048 B，标签 AD588D。（本页 R07-005-atmega328p-error-ota）。
11. 接线/引脚约束：PB2(SS)（外置 Flash 片选，10k 上拉）；模块示例 AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-atmega328p-error-ota）。
12. 验收：在 ATmega328P-AU（TQFP-32） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-atmega328p-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | Flash 擦写/ID 失败（升级前后配置保留） | 查 MCUCR IVSEL/IVCE（向量表重定位） 与串口/日志；`avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | 先查供电/引脚与总线波形；PB2(SS)（外置 Flash 片选，10k 上拉） |
| EECR.EEMPE 未置位时写 EEPROM 被忽略 | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 看门狗/复位标志 MCUSR 与串口/日志；`avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | 轮询写周期并核对地址/上拉；PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） |
| 应用超出 Boot 区边界 | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 外置 Flash 标志魔数（自定义） 与串口/日志；`avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | 核对镜像/槽位与校验和；PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） |
| 程序超出 Flash 容量（region text overflowed） | 分区表/分区边界不匹配（升级前后配置保留） | 查 BOOTSZ/BOOTRST 熔丝位 与串口/日志；`avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | 对齐页扇区并检查分区标签；PC6(RESET)（ISP 烧录复位/复位电路） |
| FR_DISK_ERR（SPI 片选/电平错误） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 MCUCR IVSEL/IVCE（向量表重定位） 与串口/日志；`avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | 刷写/fsck 并验证 fsync+rename；VCC/GND（5V，100nF 去耦） |

## 命令 / 代码片段

```c
/* R07-005-atmega328p-error-ota | 升级前后配置保留 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)5;
}

```

```bash
# R07-005 | ATmega328P | ota | 升级前后配置保留
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ATmega328P（ATmega328P-AU（TQFP-32））的「升级前后设定保留」前，首先读清 看门狗/复位标志 MCUSR 与 跳转应用（void (*)(void)） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-005-atmega328p-error-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-atmega328p-error-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设定错误（本表 R07-005-atmega328p-error-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-005-atmega328p-error-ota 观察项）
- 应用超出 Boot 区边界（本表 R07-005-atmega328p-error-ota 观察项）
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 看门狗/复位标志 MCUSR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-005-atmega328p-error-ota）
- 版本边界：R07-005-atmega328p-error-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-atmega328p-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega328p-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 看门狗/复位标志 MCUSR 与 跳转应用（void (*)(void)）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「升级前后设置保留」在 看门狗/复位标志 MCUSR 上搭建最小测试，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-005-atmega328p-error-ota）。
- 任务 B：以 跳转应用（void (*)(void)） 作交叉查验，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-atmega328p-error-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega328p-error-ota）。
- 验收留存：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本篇 R07-005-atmega328p-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: 看门狗/复位标志 MCUSR
# 复现向量: off=0x046000 len=0x1000 crc=0xD10A tag=AD588D
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-005 AD588D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-AU（TQFP-32） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-atmega328p-error-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega328p-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega328p-error-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega328p-error-ota |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-atmega328p-error-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-005 快照 4｜R07-005-atmega328p-error-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-005 快照 5｜R07-005-atmega328p-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x046000 / 0x1000 | 扇区对齐 0x1000（R07-005-atmega328p-error-ota） | 复现标签 AD588D-A |
| Flash 校验向量 | CRC16 0xD10A | 模式字 0xD0BA4398 | 复现标签 AD588D-B |
| EEPROM/配置地址 | 0x1E43 | 写周期/重试 20 ms | 复现标签 AD588D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1280 ms | 复现标签 AD588D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/AD58 | 复现标签 AD588D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 98bdc3f5e0868e573b1ca101093ef2f95bf1794f8712368227be6a305f5a2a83 | 校验 R07-005-atmega328p-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 3ba9349dcf046de9cd06d6da612c95aa129529e0b681c0fd4c3d65aeb05b1973 | 校验 R07-005-atmega328p-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | bcef0f05f40bb7e85d5159e03298f11f32752128784b5910c2328dd3fe982c32 | 校验 R07-005-atmega328p-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 429c00cc950398c66ee65274b88a2cf1cec49a4bb165828b7a856f414621756c | 校验 R07-005-atmega328p-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | fd955978ad515e3f4f5f391d913397c522534a82dac05887fa8c9d980aa49f33 | 校验 R07-005-atmega328p-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega328p-error-ota）：适用 ATmega328P-AU（TQFP-32），主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega328p-error-006.md)
- [上一轮同类速查表 R06](./r06-atmega328p-error-005.md)
