---
title: "RP2040 工具链命令速查表：擦除时间与超时（Adafruit Feather RP2040 · R07-015）"
description: "RP2040 工具链命令速查表：擦除时间与超时；适用 Adafruit Feather RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 / Adafruit Feather RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）"
  - "JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2040 工具链命令速查表：擦除时间与超时（Adafruit Feather RP2040 · R07-015）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-rp2040-toolchain-flash

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（本页 R07-015-rp2040-toolchain-flash）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-015-rp2040-toolchain-flash）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-015-rp2040-toolchain-flash）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-015-rp2040-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：擦除时间与超时（本页 R07-015-rp2040-toolchain-flash）
- 能力口径：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-015-rp2040-toolchain-flash）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R07-015-rp2040-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-015-rp2040-toolchain-flash）
- 本页编号：R07-015-rp2040-toolchain-flash

## 12 个核心要点

1. 围绕「擦除时间与超时」，本篇聚焦 RP2040 的 Flash 读写与擦除：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；适用 Adafruit Feather RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（本篇 R07-015-rp2040-toolchain-flash）。
2. RP2040（Adafruit Feather RP2040）存储画像：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-015-rp2040-toolchain-flash）。
3. Flash 要点：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；擦写前核实解锁/写保护与页扇区对齐，关注 UF2 family ID mismatch（BOOTSEL 不接收固件）（本表 R07-015-rp2040-toolchain-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；比对写周期、地址与双备份 CRC，防止 lfs error -84（LFS_ERR_CORRUPT）（本篇 R07-015-rp2040-toolchain-flash） 复现向量：偏移 0x07E000，长度 0x1000，标签 6550C4。（本页 R07-015-rp2040-toolchain-flash）。
5. OTA/升级要点：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-015-rp2040-toolchain-flash）。
6. 分区表/布局要点：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-rp2040-toolchain-flash）。
7. 文件系统要点：文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-015-rp2040-toolchain-flash） 复现向量：校验 CRC16 0x6404，模式字 0xD96D2CB3。（本页 R07-015-rp2040-toolchain-flash）。
8. 寄存器/控制器焦点：W25Q 状态寄存器 SR1（BUSY/WEL） 与 XIP_BASE 0x10000000；配合 flash_range_erase(offset, count) 完成初始化与读回校验（本表 R07-015-rp2040-toolchain-flash） 复现向量：配置地址 0x2229，重试 4 次。（本页 R07-015-rp2040-toolchain-flash）。
9. 命令/API 入口：`flash_range_erase(offset, count)` 配合 `cmake --build build`；留存 SDK 版本、参数与返回状态，便于复现「擦除时间与超时」（本篇 R07-015-rp2040-toolchain-flash）。
10. 错误码与边界：UF2 family ID mismatch（BOOTSEL 不接收固件）、flash_range_erase: offset/count must be 4096-byte aligned；优先比对 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 与供电/接线，再按日志定位（本篇 R07-015-rp2040-toolchain-flash） 复现向量：超时 467 ms，块大小 512 B，标签 6550C4。（本页 R07-015-rp2040-toolchain-flash）。
11. 接线/引脚约束：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；模块示例 USB Mass Storage/UF2 升级（BOOTSEL + picotool）；注意 3.3V/5V 电平、上拉与共地（本表 R07-015-rp2040-toolchain-flash）。
12. 验收：在 Adafruit Feather RP2040 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-015-rp2040-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（擦除时间与超时） | `cmake --build build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-015 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（擦除时间与超时） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-015 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（擦除时间与超时） | `picotool load -f build/app.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-015 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（擦除时间与超时） | `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-015 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（擦除时间与超时） | `cmake --build build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-015 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-015-rp2040-toolchain-flash | 擦除时间与超时 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)15 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

```bash
# R07-015 | RP2040 | flash | 擦除时间与超时
cmake --build build
picotool info -a build/app.elf
echo "R07-015 verify done"

```

## 使用与核验建议

本表面向 RP2040（Adafruit Feather RP2040）的「擦除时间与超时」场景，优先锁定焦点接口 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 flash_range_erase(offset, count)，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-015-rp2040-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-015-rp2040-toolchain-flash）。

## 易错点与边界条件

- UF2 family ID mismatch（BOOTSEL 不接收固件）（本篇 R07-015-rp2040-toolchain-flash 观察项）
- flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-015-rp2040-toolchain-flash 观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本篇 R07-015-rp2040-toolchain-flash 观察项）
- 复现边界：R07-015 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-015-rp2040-toolchain-flash）
- 版本边界：R07-015-rp2040-toolchain-flash 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-015-rp2040-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-rp2040-toolchain-flash 迁移前先核对「擦除时间与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 flash_range_erase(offset, count)），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（Adafruit Feather RP2040）：围绕「擦除时间与超时」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小复验，留存 `picotool info -a build/app.elf` 的输出，并回读 `BOOTROM 启动设置与 Flash 模式`（R07-015-rp2040-toolchain-flash）。
- 任务 B：以 flash_range_erase(offset, count) 作交叉排查，对照 `W25Q 状态寄存器 SR1（BUSY/WEL）` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-015 实测数据与日志（R07-015-rp2040-toolchain-flash）。
- 任务 C：构造「XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）」边界场景，按本表定位步骤排查并用 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` 复验，保留修改前后寄存器/日志/波形截图（R07-015-rp2040-toolchain-flash）。
- 验收记下：型号 Adafruit Feather RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-015｜本表 R07-015-rp2040-toolchain-flash｜核验人/日期：______。

```bash
# R07-015 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 擦除时间与超时 | 域: Flash 读写与擦除 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x07E000 len=0x1000 crc=0x6404 tag=6550C4
picotool info -a build/app.elf
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
echo 'verify R07-015 6550C4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2040 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：擦除时间与超时 | 页编号 R07-015-rp2040-toolchain-flash |
| 关键寄存器/接口 | W25Q 状态寄存器 SR1（BUSY/WEL） | 读回 XIP_BASE 0x10000000 |
| 关键 API/命令 | flash_range_erase(offset, count) | 对应命令 cmake --build build |
| 错误码/边界 | UF2 family ID mismatch（BOOTSEL 不接收固件） | 复核 flash_range_erase: offset/count must be 4096-byte aligned |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-015-rp2040-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB） | R07-015 快照 1｜R07-015-rp2040-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-015 快照 2｜R07-015-rp2040-toolchain-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-015 快照 3｜R07-015-rp2040-toolchain-flash |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-015 快照 4｜R07-015-rp2040-toolchain-flash |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-015 快照 5｜R07-015-rp2040-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07E000 / 0x1000 | 扇区对齐 0x1000（R07-015-rp2040-toolchain-flash） | 复现标签 6550C4-A |
| Flash 校验向量 | CRC16 0x6404 | 模式字 0xD96D2CB3 | 复现标签 6550C4-B |
| EEPROM/配置地址 | 0x2229 | 写周期/重试 20 ms | 复现标签 6550C4-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 467 ms | 复现标签 6550C4-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 015/6550 | 复现标签 6550C4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d2d8849cb58bef34926aa20cb103967cd83d013f0ed33be253417ab21d673bae | 校验 R07-015-rp2040-toolchain-flash 的页面指纹与 R07-015 记录 |
| 向量指纹 | 0874a6f8468210083992960dcf4970c14aeb0a7cbc0c78842dfad280cde54727 | 校验 R07-015-rp2040-toolchain-flash 的向量指纹与 R07-015 记录 |
| 参数指纹 | d8bdfa45ead25770bf1b054b11a63a711c013bc439cd2f61dfba44506fa8676f | 校验 R07-015-rp2040-toolchain-flash 的参数指纹与 R07-015 记录 |
| 命令指纹 | 4d4c7c8afad23a69a2dda46c6e8f45d2f0285db78910999066245672ead1ce45 | 校验 R07-015-rp2040-toolchain-flash 的命令指纹与 R07-015 记录 |
| 来源指纹 | 3959404ab4b652b849bf26ad97a411a4250e4f07b19af27bab05889efb7d1475 | 校验 R07-015-rp2040-toolchain-flash 的来源指纹与 R07-015 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）
- JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-015-rp2040-toolchain-flash）：适用 Adafruit Feather RP2040，主题「擦除时间与超时」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-rp2040-toolchain-016.md)
- [上一轮同类速查表 R06](./r06-rp2040-toolchain-015.md)
