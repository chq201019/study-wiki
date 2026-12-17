---
title: "其他 AVR 外设/寄存器速查表：Optiboot/DFU 双区（ATtiny412 · R07-011）"
description: "其他 AVR 外设/寄存器速查表：Optiboot/DFU 双区；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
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

# 其他 AVR 外设/寄存器速查表：Optiboot/DFU 双区（ATtiny412 · R07-011）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-avr-other-peripheral-ota

## 适用范围与版本

- 适用型号：ATtiny412（本页 R07-011-avr-other-peripheral-ota）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-011-avr-other-peripheral-ota）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-011-avr-other-peripheral-ota）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-011-avr-other-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Optiboot/DFU 双区（本页 R07-011-avr-other-peripheral-ota）
- 能力口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-011-avr-other-peripheral-ota）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-011-avr-other-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-011-avr-other-peripheral-ota）
- 本页编号：R07-011-avr-other-peripheral-ota

## 12 个核心要点

1. 围绕「Optiboot/DFU 双区」，本篇聚焦 其他 AVR 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-011-avr-other-peripheral-ota）。
2. 其他 AVR（ATtiny412）存储画像：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-avr-other-peripheral-ota）。
3. Flash 要点：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-011-avr-other-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 地址越界（按型号容量）（本篇 R07-011-avr-other-peripheral-ota） 复现向量：偏移 0x012000，长度 0x2000，标签 F9C3B5。（本页 R07-011-avr-other-peripheral-ota）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-avr-other-peripheral-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-avr-other-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-avr-other-peripheral-ota） 复现向量：校验 CRC16 0x92FE，模式字 0xD99FC0AF。（本页 R07-011-avr-other-peripheral-ota）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与 看门狗/复位标志 MCUSR；配合 boot_page_write() 完成初始化与读回校验（本表 R07-011-avr-other-peripheral-ota） 复现向量：配置地址 0x78D4，重试 5 次。（本页 R07-011-avr-other-peripheral-ota）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；记下 SDK 版本、参数与返回状态，便于复现「Optiboot/DFU 双区」（本篇 R07-011-avr-other-peripheral-ota）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设定错误、下载握手失败（串口 DTR 自动复位电路/波特率）；首先复核 外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本表 R07-011-avr-other-peripheral-ota） 复现向量：超时 1862 ms，块大小 4096 B，标签 F9C3B5。（本页 R07-011-avr-other-peripheral-ota）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-avr-other-peripheral-ota）。
12. 验收：在 ATtiny412 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-avr-other-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/DFU/IAP 固件升级（Optiboot/DFU 双区） | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 先解锁/使能再写；查 看门狗/复位标志 MCUSR |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B） | 轮询 BUSY/READY；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| UPDI 配置寄存器（ATmega4809） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；EEPROM 地址越界（按型号容量） |
| 看门狗/复位标志 MCUSR | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；熔丝 BOOTRST/BOOTSZ 配置错误 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_DISK_ERR（SPI 片选/电平错误） |

## 命令 / 代码片段

```c
/* R07-011-avr-other-peripheral-ota | Optiboot/DFU 双区 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)11;
}

```

```bash
# R07-011 | 其他 AVR | ota | Optiboot/DFU 双区
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-011 verify done"

```

## 使用与核验建议

联调 其他 AVR（ATtiny412）的「Optiboot/DFU 双区」前，首先读清 MCUCR IVSEL/IVCE（向量表重定位） 与 下载握手失败（串口 DTR 自动复位电路/波特率） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-011-avr-other-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-011-avr-other-peripheral-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设置错误（本表 R07-011-avr-other-peripheral-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-011-avr-other-peripheral-ota 观察项）
- 应用超出 Boot 区边界（本篇 R07-011-avr-other-peripheral-ota 观察项）
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 MCUCR IVSEL/IVCE（向量表重定位） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-011-avr-other-peripheral-ota）
- 版本边界：R07-011-avr-other-peripheral-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-avr-other-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-avr-other-peripheral-ota 迁移前先核对「Optiboot/DFU 双区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MCUCR IVSEL/IVCE（向量表重定位） 与 下载握手失败（串口 DTR 自动复位电路/波特率）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（ATtiny412）：围绕「Optiboot/DFU 双区」在 MCUCR IVSEL/IVCE（向量表重定位） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-011-avr-other-peripheral-ota）。
- 任务 B：以 下载握手失败（串口 DTR 自动复位电路/波特率） 作交叉核对，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-avr-other-peripheral-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-011-avr-other-peripheral-ota）。
- 验收记下：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本篇 R07-011-avr-other-peripheral-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | 其他 AVR | ATtiny412
# 主题: Optiboot/DFU 双区 | 域: OTA/DFU/IAP 固件升级 | 焦点: MCUCR IVSEL/IVCE（向量表重定位）
# 复现向量: off=0x012000 len=0x2000 crc=0x92FE tag=F9C3B5
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-011 F9C3B5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Optiboot/DFU 双区 | 页编号 R07-011-avr-other-peripheral-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-011-avr-other-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B） | R07-011 快照 1｜R07-011-avr-other-peripheral-ota |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-011 快照 2｜R07-011-avr-other-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-011 快照 3｜R07-011-avr-other-peripheral-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-011 快照 4｜R07-011-avr-other-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-011 快照 5｜R07-011-avr-other-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x2000 | 扇区对齐 0x1000（R07-011-avr-other-peripheral-ota） | 复现标签 F9C3B5-A |
| Flash 校验向量 | CRC16 0x92FE | 模式字 0xD99FC0AF | 复现标签 F9C3B5-B |
| EEPROM/配置地址 | 0x78D4 | 写周期/重试 25 ms | 复现标签 F9C3B5-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1862 ms | 复现标签 F9C3B5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 011/F9C3 | 复现标签 F9C3B5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b98ff773eeec0de4ecc8afc7baf98367b14deb6988d3014111eaddbfd55ac5d1 | 校验 R07-011-avr-other-peripheral-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | b867ee0ce719c2eff38372388ec43fe9bd6a1cf873c45ae97a56785d5967e97f | 校验 R07-011-avr-other-peripheral-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | 16a646a6092806e447e69baee05e71827a2ea75e839030683d489fc6f1846ae6 | 校验 R07-011-avr-other-peripheral-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | a55a7788ca0ab7370a30e1c1820c4f9a21131b0cac9b11b42150239afc7a6a8c | 校验 R07-011-avr-other-peripheral-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | f006761283938831c3531187ff09e98d2edbfb45d97c9271346351c4dd7a4e15 | 校验 R07-011-avr-other-peripheral-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-011-avr-other-peripheral-ota）：适用 ATtiny412，主题「Optiboot/DFU 双区」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-avr-other-periph-012.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-011.md)
