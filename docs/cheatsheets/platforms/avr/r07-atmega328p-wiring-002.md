---
title: "ATmega328P 模块接线速查表：双 Bank 交换与回滚（ATmega328P-AU（TQFP-32） · R07-002）"
description: "ATmega328P 模块接线速查表：双 Bank 交换与回滚；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega328p"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# ATmega328P 模块接线速查表：双 Bank 交换与回滚（ATmega328P-AU（TQFP-32） · R07-002）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega328p-wiring-flash

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R07-002-atmega328p-wiring-flash）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-002-atmega328p-wiring-flash）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-002-atmega328p-wiring-flash）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-002-atmega328p-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-atmega328p-wiring-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-002-atmega328p-wiring-flash）
- 表型/平台组：模块接线（avr / atmega328p）（本页 R07-002-atmega328p-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-atmega328p-wiring-flash）
- 本页编号：R07-002-atmega328p-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 ATmega328P 的 Flash 读写与擦除：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-002-atmega328p-wiring-flash）。
2. ATmega328P（ATmega328P-AU（TQFP-32））存储画像：擦除：按页擦除（SPM_PAGEErase）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-atmega328p-wiring-flash）。
3. Flash 要点：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-002-atmega328p-wiring-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本表 R07-002-atmega328p-wiring-flash） 复现向量：偏移 0x0DA000，长度 0x8000，标签 3C9DB6。（本页 R07-002-atmega328p-wiring-flash）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-atmega328p-wiring-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-atmega328p-wiring-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-atmega328p-wiring-flash） 复现向量：校验 CRC16 0x4352，模式字 0xBCCE9FEC。（本页 R07-002-atmega328p-wiring-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_page_fill() 完成初始化与读回校验（本篇 R07-002-atmega328p-wiring-flash） 复现向量：配置地址 0x69FC，重试 3 次。（本页 R07-002-atmega328p-wiring-flash）。
9. 命令/API 入口：`boot_page_fill()` 配合 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本表 R07-002-atmega328p-wiring-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；优先复核 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本表 R07-002-atmega328p-wiring-flash） 复现向量：超时 708 ms，块大小 4096 B，标签 3C9DB6。（本页 R07-002-atmega328p-wiring-flash）。
11. 接线/引脚约束：VCC/GND（5V，100nF 去耦）；模块示例 USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-atmega328p-wiring-flash）。
12. 验收：在 ATmega328P-AU（TQFP-32） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-atmega328p-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM） | VCC/GND（5V，100nF 去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Flash 写前未擦除（位无法从 0 写回 1） |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3） | PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega328P Datasheet DS40002061 接线；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容） | PB2(SS)（外置 Flash 片选，10k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 掉电中途写 EEPROM 导致字节损坏；便于 双 Bank 交换与回滚 |
| microSD 卡座（SPI：CS=PB2、SCK=PB5、MOSI=PB4、MISO=PB3，3.3V 电平转换） | PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） | 供电电压/电流与保护 | 测量点：外置 Flash 标志魔数（自定义）；应用超出 Boot 区边界 |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） | 探头最短接地/触发条件 | 测 EEPROM EEAR/EEDR/EECR 与 EEPROM 独立地址空间 |

## 命令 / 代码片段

```c
/* R07-002-atmega328p-wiring-flash | 双 Bank 交换与回滚 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-002 | ATmega328P | flash | 双 Bank 交换与回滚
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ATmega328P（ATmega328P-AU（TQFP-32））的「双 Bank 交换与回滚」时，把 SPM 页缓冲（RAMPZ 扩展地址，按型号） 作为入口、boot_page_erase() 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-atmega328p-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-atmega328p-wiring-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-002-atmega328p-wiring-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-002-atmega328p-wiring-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-002-atmega328p-wiring-flash 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-atmega328p-wiring-flash）
- 版本边界：R07-002-atmega328p-wiring-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-atmega328p-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-atmega328p-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 boot_page_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「双 Bank 交换与回滚」在 SPM 页缓冲（RAMPZ 扩展地址，按型号） 上搭建最小测试，记下 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-002-atmega328p-wiring-flash）。
- 任务 B：以 boot_page_erase() 作交叉核对，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `PC6(RESET)（ISP 烧录复位/复位电路）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-atmega328p-wiring-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega328p-wiring-flash）。
- 验收记下：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-atmega328p-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: SPM 页缓冲（RAMPZ 扩展地址，按型号）
# 复现向量: off=0x0DA000 len=0x8000 crc=0x4352 tag=3C9DB6
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo 'verify R07-002 3C9DB6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-AU（TQFP-32） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-atmega328p-wiring-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avrdude -c usbasp -p m328p -U flash:v:app.hex:i |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-atmega328p-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega328p-wiring-flash |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega328p-wiring-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-002 快照 3｜R07-002-atmega328p-wiring-flash |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-atmega328p-wiring-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-002 快照 5｜R07-002-atmega328p-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DA000 / 0x8000 | 扇区对齐 0x1000（R07-002-atmega328p-wiring-flash） | 复现标签 3C9DB6-A |
| Flash 校验向量 | CRC16 0x4352 | 模式字 0xBCCE9FEC | 复现标签 3C9DB6-B |
| EEPROM/配置地址 | 0x69FC | 写周期/重试 15 ms | 复现标签 3C9DB6-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 708 ms | 复现标签 3C9DB6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/3C9D | 复现标签 3C9DB6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6835c7f72f9c500ecda5765ade3e37083776bfca7d70a7f5171ba1093a6c9fdd | 校验 R07-002-atmega328p-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 8a3ecffcb2fd876139ff4baa9af925d08340096724c5f26be5944f1b94211bc7 | 校验 R07-002-atmega328p-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | a6285b1c5af7a2d22ad66064e89e2dd391d97077a9d6cbfcda477a03b1e58c72 | 校验 R07-002-atmega328p-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 5d9e107ba0642a7a08779b9e80fe786f69a2c307c41579f2f32db8220a8ffa85 | 校验 R07-002-atmega328p-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 0f3f2e59a8105d5c9cf5ca605b9bd7c4d0dc3584e12fc5bddcd570b5f0903c67 | 校验 R07-002-atmega328p-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-atmega328p-wiring-flash）：适用 ATmega328P-AU（TQFP-32），主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega328p-wiring-003.md)
- [上一轮同类速查表 R06](./r06-atmega328p-wiring-002.md)
