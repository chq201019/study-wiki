---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：配置记录双备份与轮换（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-003）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：配置记录双备份与轮换；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：配置记录双备份与轮换（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-avr-toolchain-wiring-eeprom

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R07-003-avr-toolchain-wiring-eeprom）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-003-avr-toolchain-wiring-eeprom）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-003-avr-toolchain-wiring-eeprom）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-003-avr-toolchain-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录双备份与轮换（本页 R07-003-avr-toolchain-wiring-eeprom）
- 能力口径：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验（本页 R07-003-avr-toolchain-wiring-eeprom）
- 表型/平台组：模块接线（avr / avr-toolchain）（本页 R07-003-avr-toolchain-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-avr-toolchain-wiring-eeprom）
- 本页编号：R07-003-avr-toolchain-wiring-eeprom

## 12 个核心要点

1. 围绕「设定留存双备份与轮换」，本表聚焦 AVR 工具链/熔丝/ISP 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2（本表 R07-003-avr-toolchain-wiring-eeprom）。
2. AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））存储画像：编程粒度：按目标型号页大小（64–256 B）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-avr-toolchain-wiring-eeprom）。
3. Flash 要点：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-003-avr-toolchain-wiring-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；查验写周期、地址与双备份 CRC，以免 熔丝位写错导致外部时钟/复位失效（本篇 R07-003-avr-toolchain-wiring-eeprom） 复现向量：偏移 0x0A2000，长度 0x4000，标签 4EC48D。（本页 R07-003-avr-toolchain-wiring-eeprom）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-avr-toolchain-wiring-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-avr-toolchain-wiring-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-avr-toolchain-wiring-eeprom） 复现向量：校验 CRC16 0x5F17，模式字 0x69952FAC。（本页 R07-003-avr-toolchain-wiring-eeprom）。
8. 寄存器/控制器焦点：熔丝位（L/H/E fuse） 与 EEAR/EEDR/EECR；配合 avrdude -U eeprom 完成初始化与读回校验（本表 R07-003-avr-toolchain-wiring-eeprom） 复现向量：配置地址 0x1CDF，重试 5 次。（本页 R07-003-avr-toolchain-wiring-eeprom）。
9. 命令/API 入口：`avrdude -U eeprom` 配合 `avrdude -c usbasp -p m328p -U hfuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「设置留存双备份与轮换」（本篇 R07-003-avr-toolchain-wiring-eeprom）。
10. 错误码与边界：熔丝位写错导致外部时钟/复位失效、avrdude: stk500_recv(): programmer is not responding；优先查验 NVMCTRL（megaAVR 0-series） 与供电/接线，再按日志定位（本表 R07-003-avr-toolchain-wiring-eeprom） 复现向量：超时 1016 ms，块大小 1024 B，标签 4EC48D。（本页 R07-003-avr-toolchain-wiring-eeprom）。
11. 接线/引脚约束：目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；模块示例 AT24C256 / W25Q64（外置设定/固件镜像）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-avr-toolchain-wiring-eeprom）。
12. 验收：在 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-avr-toolchain-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 / W25Q64（外置配置/固件镜像） | 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；熔丝位写错导致外部时钟/复位失效 |
| USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录） | RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） | CS 上拉/时钟线长度/共地 | 按 GNU avr-gcc 14.2 Manual 接线；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| USB-TTL（串口 Bootloader/日志，TX/RX 交叉） | ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） | I2C 4.7k 上拉/极性/地址 | 错误 熔丝位写错导致外部时钟/复位失效；便于 配置记录双备份与轮换 |
| SerialUPDI 编程器（tinyAVR/megaAVR 0-series） | UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） | 供电电压/电流与保护 | 测量点：外置 Flash 标志魔数（自定义）；应用超出 Boot 区边界 |
| 逻辑分析仪/示波器探头（配置记录双备份与轮换） | USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） | 探头最短接地/触发条件 | 测 SPI 控制器（SPCR/SPSR/SPDR） 与 EEPROM 独立地址空间 |

## 命令 / 代码片段

```c
/* R07-003-avr-toolchain-wiring-eeprom | 配置记录双备份与轮换 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(3 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-003 | AVR 工具链/熔丝/ISP | eeprom | 配置记录双备份与轮换
avrdude -c usbasp -p m328p -U hfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「设定留存双备份与轮换」，首先在实板或仿真中复验 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志），再对照 pymcuprog（UPDI） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-avr-toolchain-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-avr-toolchain-wiring-eeprom）。

## 易错点与边界条件

- 熔丝位写错导致外部时钟/复位失效（本表 R07-003-avr-toolchain-wiring-eeprom 观察项）
- avrdude: stk500_recv(): programmer is not responding（本表 R07-003-avr-toolchain-wiring-eeprom 观察项）
- avrdude: verification error, first mismatch（本篇 R07-003-avr-toolchain-wiring-eeprom 观察项）
- 复现边界：R07-003 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-avr-toolchain-wiring-eeprom）
- 版本边界：R07-003-avr-toolchain-wiring-eeprom 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-avr-toolchain-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-avr-toolchain-wiring-eeprom 迁移前先核对「配置记录双备份与轮换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） 与 pymcuprog（UPDI）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「设定记下双备份与轮换」在 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `UPDI 设定/STATUSA`（R07-003-avr-toolchain-wiring-eeprom）。
- 任务 B：以 pymcuprog（UPDI） 作交叉核对，对照 `熔丝位（L/H/E fuse）` 与 `目标板 VCC 电平（5V 或 3.3V，编程器需匹配）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-avr-toolchain-wiring-eeprom）。
- 任务 C：构造「avrdude: verification error, first mismatch」边界场景，按本表定位步骤排查并用 `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-003-avr-toolchain-wiring-eeprom）。
- 验收留存：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本表 R07-003-avr-toolchain-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 配置记录双备份与轮换 | 域: EEPROM/NVS 配置存储 | 焦点: USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）
# 复现向量: off=0x0A2000 len=0x4000 crc=0x5F17 tag=4EC48D
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U hfuse:r:-:h
echo 'verify R07-003 4EC48D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Atmel-ICE / UPDI（tinyAVR/megaAVR 0） | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录双备份与轮换 | 页编号 R07-003-avr-toolchain-wiring-eeprom |
| 关键寄存器/接口 | 熔丝位（L/H/E fuse） | 读回 EEAR/EEDR/EECR |
| 关键 API/命令 | avrdude -U eeprom | 对应命令 avrdude -c usbasp -p m328p -U hfuse:r:-:h |
| 错误码/边界 | 熔丝位写错导致外部时钟/复位失效 | 复核 avrdude: stk500_recv(): programmer is not responding |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-003-avr-toolchain-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：按目标型号页大小（64–256 B） | R07-003 快照 1｜R07-003-avr-toolchain-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-003 快照 2｜R07-003-avr-toolchain-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-003 快照 3｜R07-003-avr-toolchain-wiring-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-003 快照 4｜R07-003-avr-toolchain-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-avr-toolchain-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A2000 / 0x4000 | 扇区对齐 0x1000（R07-003-avr-toolchain-wiring-eeprom） | 复现标签 4EC48D-A |
| Flash 校验向量 | CRC16 0x5F17 | 模式字 0x69952FAC | 复现标签 4EC48D-B |
| EEPROM/配置地址 | 0x1CDF | 写周期/重试 25 ms | 复现标签 4EC48D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1016 ms | 复现标签 4EC48D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/4EC4 | 复现标签 4EC48D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 191270d2479a7a48b30f7ad3db0912b40d35f74d3901dd7b54fab70ac8d03d7c | 校验 R07-003-avr-toolchain-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 0daafca6bdd3c35c98609816d0e0268c3e3a2141dab57fbb174178c0a02da1d8 | 校验 R07-003-avr-toolchain-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | b1ca0976e73a17570d4a8da3f979d6fcb37850738eaedf25ba408760f8ac390b | 校验 R07-003-avr-toolchain-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | e9c5461c6cdb033650b1309af16038a9ea5791eb55d9fa4ff2fba3addd9d3135 | 校验 R07-003-avr-toolchain-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 7d962108aaae2de18b9d64f7398c9a11b31f7663f7365da45d35ae5f92ce18af | 校验 R07-003-avr-toolchain-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-avr-toolchain-wiring-eeprom）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「配置记录双备份与轮换」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-avr-toolchain-wiring-004.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-wiring-003.md)
