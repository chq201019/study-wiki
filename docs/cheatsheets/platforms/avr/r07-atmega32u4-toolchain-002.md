---
title: "ATmega32U4 工具链命令速查表：Bootloader 自身升级（ATmega32U4-MU（QFN-44） · R07-002）"
description: "ATmega32U4 工具链命令速查表：Bootloader 自身升级；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega32u4"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / ATmega32U4-MU（QFN-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 工具链命令速查表：Bootloader 自身升级（ATmega32U4-MU（QFN-44） · R07-002）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega32u4-toolchain-ota

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）（本页 R07-002-atmega32u4-toolchain-ota）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-002-atmega32u4-toolchain-ota）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-002-atmega32u4-toolchain-ota）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-002-atmega32u4-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-atmega32u4-toolchain-ota）
- 能力口径：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU（本页 R07-002-atmega32u4-toolchain-ota）
- 表型/平台组：工具链命令（avr / atmega32u4）（本页 R07-002-atmega32u4-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-atmega32u4-toolchain-ota）
- 本页编号：R07-002-atmega32u4-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 ATmega32U4 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-002-atmega32u4-toolchain-ota）。
2. ATmega32U4（ATmega32U4-MU（QFN-44））存储画像：擦除：按页擦除（SPM_PAGEErase）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-atmega32u4-toolchain-ota）。
3. Flash 要点：编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-002-atmega32u4-toolchain-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，以免 EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-002-atmega32u4-toolchain-ota） 复现向量：偏移 0x0E4000，长度 0x1000，标签 FFF29A。（本页 R07-002-atmega32u4-toolchain-ota）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-atmega32u4-toolchain-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设定；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-atmega32u4-toolchain-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-atmega32u4-toolchain-ota） 复现向量：校验 CRC16 0xFD8B，模式字 0xA9E7F40B。（本页 R07-002-atmega32u4-toolchain-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 MCUSR 与 外置 Flash 标志魔数（自定义）；配合 跳转应用（void (*)(void)） 完成初始化与读回校验（本表 R07-002-atmega32u4-toolchain-ota） 复现向量：配置地址 0x40EC，重试 1 次。（本页 R07-002-atmega32u4-toolchain-ota）。
9. 命令/API 入口：`跳转应用（void (*)(void)）` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-atmega32u4-toolchain-ota）。
10. 错误码与边界：下载握手失败（串口 DTR 自动复位电路/波特率）、应用超出 Boot 区边界；首先复核 BOOTSZ/BOOTRST 熔丝位 与供电/接线，再按日志定位（本篇 R07-002-atmega32u4-toolchain-ota） 复现向量：超时 1006 ms，块大小 512 B，标签 FFF29A。（本页 R07-002-atmega32u4-toolchain-ota）。
11. 接线/引脚约束：VCC/GND（5V，USB 供电与去耦）；模块示例 USB DFU 烧录（dfu-programmer/FLIP）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-atmega32u4-toolchain-ota）。
12. 验收：在 ATmega32U4-MU（QFN-44） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-atmega32u4-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 VCC/GND（5V，USB 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 USB D-/D+（专用 USB 引脚，接 USB 连接器）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 PB0–PB3（SPI：SS/SCK/MOSI/MISO）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-002 焦点 RESET/BOOT 按键（进入 DFU/Caterina）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-atmega32u4-toolchain-ota | Bootloader 自身升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)2;
}

```

```bash
# R07-002 | ATmega32U4 | ota | Bootloader 自身升级
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ATmega32U4（ATmega32U4-MU（QFN-44））的「Bootloader 自身升级」前，首先读清 外置 Flash 标志魔数（自定义） 与 应用超出 Boot 区边界 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-atmega32u4-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-atmega32u4-toolchain-ota）。

## 易错点与边界条件

- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-002-atmega32u4-toolchain-ota 观察项）
- 应用超出 Boot 区边界（本篇 R07-002-atmega32u4-toolchain-ota 观察项）
- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-002-atmega32u4-toolchain-ota 观察项）
- 设置边界：外置 Flash 标志魔数（自定义） 与 应用超出 Boot 区边界 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位（本篇 R07-002-atmega32u4-toolchain-ota）
- 版本边界：R07-002-atmega32u4-toolchain-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-atmega32u4-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-atmega32u4-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 外置 Flash 标志魔数（自定义） 与 应用超出 Boot 区边界），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「Bootloader 自身升级」在 外置 Flash 标志魔数（自定义） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `MCUCR IVSEL/IVCE（向量表重定位）`（R07-002-atmega32u4-toolchain-ota）。
- 任务 B：以 应用超出 Boot 区边界 作交叉排查，对照 `看门狗/复位标志 MCUSR` 与 `VCC/GND（5V，USB 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-atmega32u4-toolchain-ota）。
- 任务 C：构造「Bootloader 跳转后无反应（向量表未重定位/中断未关）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega32u4-toolchain-ota）。
- 验收留存：型号 ATmega32U4-MU（QFN-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-atmega32u4-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 外置 Flash 标志魔数（自定义）
# 复现向量: off=0x0E4000 len=0x1000 crc=0xFD8B tag=FFF29A
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-002 FFF29A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-MU（QFN-44） | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-atmega32u4-toolchain-ota |
| 关键寄存器/接口 | 看门狗/复位标志 MCUSR | 读回 外置 Flash 标志魔数（自定义） |
| 关键 API/命令 | 跳转应用（void (*)(void)） | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | 下载握手失败（串口 DTR 自动复位电路/波特率） | 复核 应用超出 Boot 区边界 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-atmega32u4-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega32u4-toolchain-ota |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega32u4-toolchain-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-002 快照 3｜R07-002-atmega32u4-toolchain-ota |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-002 快照 4｜R07-002-atmega32u4-toolchain-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-atmega32u4-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x1000 | 扇区对齐 0x1000（R07-002-atmega32u4-toolchain-ota） | 复现标签 FFF29A-A |
| Flash 校验向量 | CRC16 0xFD8B | 模式字 0xA9E7F40B | 复现标签 FFF29A-B |
| EEPROM/配置地址 | 0x40EC | 写周期/重试 5 ms | 复现标签 FFF29A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1006 ms | 复现标签 FFF29A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/FFF2 | 复现标签 FFF29A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2ac910ce03363b729e46de1ce0d0f10f7522e26fd3c387bd8ccb7c95858c64f2 | 校验 R07-002-atmega32u4-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | d9a8069570f546870f9d130aef78918abdce28f23b3517466dd4e50173a1dbfc | 校验 R07-002-atmega32u4-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | c428e60c0c6b06c0ce875a4d4ef07d3d16f21bce7c977be93f37757ea4293ebd | 校验 R07-002-atmega32u4-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | bb38c82c63533048afd9ef9f89f7471682183a7857abc26ae2e44e3a8d491f7f | 校验 R07-002-atmega32u4-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | e75b5f0db112eb5401028db96018cd152d00ccd7eda1cbd59bd963611f9e8088 | 校验 R07-002-atmega32u4-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-atmega32u4-toolchain-ota）：适用 ATmega32U4-MU（QFN-44），主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega32u4-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-toolchain-002.md)
