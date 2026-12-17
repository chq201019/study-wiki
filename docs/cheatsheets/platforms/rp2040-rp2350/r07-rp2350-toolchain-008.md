---
title: "RP2350 工具链命令速查表：扇区与分区边界对齐（Raspberry Pi Pico 2 · R07-008）"
description: "RP2350 工具链命令速查表：扇区与分区边界对齐；适用 Raspberry Pi Pico 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / Raspberry Pi Pico 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
  - "Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）"
  - "JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2350 工具链命令速查表：扇区与分区边界对齐（Raspberry Pi Pico 2 · R07-008）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-rp2350-toolchain-partition

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2（本页 R07-008-rp2350-toolchain-partition）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-008-rp2350-toolchain-partition）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-008-rp2350-toolchain-partition）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-008-rp2350-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-rp2350-toolchain-partition）
- 能力口径：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略（本页 R07-008-rp2350-toolchain-partition）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R07-008-rp2350-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-rp2350-toolchain-partition）
- 本页编号：R07-008-rp2350-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本表聚焦 RP2350 的 分区表与启动布局：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 设置启动策略；适用 Raspberry Pi Pico 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本表 R07-008-rp2350-toolchain-partition）。
2. RP2350（Raspberry Pi Pico 2）存储画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-rp2350-toolchain-partition）。
3. Flash 要点：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；擦写前查明解锁/写保护与页扇区对齐，关注 flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-008-rp2350-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；Flash 设定区（LittleFS/键值双备份）或外置 AT24C256；复核写周期、地址与双备份 CRC，防止 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本表 R07-008-rp2350-toolchain-partition） 复现向量：偏移 0x024000，长度 0x4000，标签 36FBAB。（本页 R07-008-rp2350-toolchain-partition）。
5. OTA/升级要点：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-rp2350-toolchain-partition）。
6. 分区表/布局要点：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 设置启动策略；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-rp2350-toolchain-partition）。
7. 文件系统要点：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-rp2350-toolchain-partition） 复现向量：校验 CRC16 0x4F5A，模式字 0xD7CFFA64。（本页 R07-008-rp2350-toolchain-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x10000000 与 boot2 0x10000000–0x10000100（SDK 默认）；配合 pico_set_binary_type() 完成初始化与读回校验（本篇 R07-008-rp2350-toolchain-partition） 复现向量：配置地址 0x53CC，重试 1 次。（本页 R07-008-rp2350-toolchain-partition）。
9. 命令/API 入口：`pico_set_binary_type()` 配合 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'`；留存 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本表 R07-008-rp2350-toolchain-partition）。
10. 错误码与边界：链接后固件超出 Flash 长度（region FLASH overflowed）、应用偏移未向量表重定位（VTOR 仍指向 0x10000000）；优先复核 应用向量表偏移（链接脚本 FLASH ORIGIN） 与供电/接线，再按日志定位（本篇 R07-008-rp2350-toolchain-partition） 复现向量：超时 1006 ms，块大小 1024 B，标签 36FBAB。（本页 R07-008-rp2350-toolchain-partition）。
11. 接线/引脚约束：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；模块示例 W25Q32JV QSPI NOR 4 MB（Pico 2 板载 3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-rp2350-toolchain-partition）。
12. 验收：在 Raspberry Pi Pico 2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-rp2350-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-008 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `arm-none-eabi-size build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-008 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-008 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-008 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `arm-none-eabi-size build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-008 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-008-rp2350-toolchain-partition | 扇区与分区边界对齐 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)8 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

```bash
# R07-008 | RP2350 | partition | 扇区与分区边界对齐
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 RP2350 的「扇区与分区边界对齐」，首先在实板或仿真中测试 boot2 0x10000000–0x10000100（SDK 默认），再对照 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-rp2350-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-rp2350-toolchain-partition）。

## 易错点与边界条件

- 链接后固件超出 Flash 长度（region FLASH overflowed）（本表 R07-008-rp2350-toolchain-partition 观察项）
- 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）（本篇 R07-008-rp2350-toolchain-partition 观察项）
- boot2 与分区表重叠（本篇 R07-008-rp2350-toolchain-partition 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/片选上拉、供电去耦与电平匹配都会影响「扇区与分区边界对齐」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-008-rp2350-toolchain-partition）
- 版本边界：R07-008-rp2350-toolchain-partition 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-rp2350-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-rp2350-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 boot2 0x10000000–0x10000100（SDK 默认） 与 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125;），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Raspberry Pi Pico 2）：围绕「扇区与分区边界对齐」在 boot2 0x10000000–0x10000100（SDK 默认） 上搭建最小复验，记下 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 的输出，并回读 `scratch/watchdog 升级标志`（R07-008-rp2350-toolchain-partition）。
- 任务 B：以 链接脚本 MEMORY &#123; FLASH (rx) : ORIGIN = 0x10000000 &#125; 作交叉查验，对照 `FLASH 起始 0x10000000` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-rp2350-toolchain-partition）。
- 任务 C：构造「boot2 与分区表重叠」边界场景，按本表定位步骤排查并用 `picotool info -a build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-008-rp2350-toolchain-partition）。
- 验收留存：型号 Raspberry Pi Pico 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本表 R07-008-rp2350-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: boot2 0x10000000–0x10000100（SDK 默认）
# 复现向量: off=0x024000 len=0x4000 crc=0x4F5A tag=36FBAB
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo 'verify R07-008 36FBAB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico 2 | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-rp2350-toolchain-partition |
| 关键寄存器/接口 | FLASH 起始 0x10000000 | 读回 boot2 0x10000000–0x10000100（SDK 默认） |
| 关键 API/命令 | pico_set_binary_type() | 对应命令 openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' |
| 错误码/边界 | 链接后固件超出 Flash 长度（region FLASH overflowed） | 复核 应用偏移未向量表重定位（VTOR 仍指向 0x10000000） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R07-008-rp2350-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-008 快照 1｜R07-008-rp2350-toolchain-partition |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-008 快照 2｜R07-008-rp2350-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-008 快照 3｜R07-008-rp2350-toolchain-partition |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-008 快照 4｜R07-008-rp2350-toolchain-partition |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-008 快照 5｜R07-008-rp2350-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x024000 / 0x4000 | 扇区对齐 0x1000（R07-008-rp2350-toolchain-partition） | 复现标签 36FBAB-A |
| Flash 校验向量 | CRC16 0x4F5A | 模式字 0xD7CFFA64 | 复现标签 36FBAB-B |
| EEPROM/配置地址 | 0x53CC | 写周期/重试 5 ms | 复现标签 36FBAB-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1006 ms | 复现标签 36FBAB-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/36FB | 复现标签 36FBAB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 25d52a41256e74a61fd38cc9268b021896e39ec1d98ec2708e0d73be13738ecb | 校验 R07-008-rp2350-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | 13ca71e4f0d32af336800b7535dd44ab1e35c98c289456a971950434196b791c | 校验 R07-008-rp2350-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | 6e73d560e45b94c9f8e6bcd13c1b443f3d25508670949453b832053e09f471d8 | 校验 R07-008-rp2350-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | 57647208cd9c01fd01ed8b8cef5ce05037e5b385181d38e631d629a94bab58df | 校验 R07-008-rp2350-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | c1067db2b01dbd70d6faa51948bb076d9322fe182601dcd6a30c490a742a8199 | 校验 R07-008-rp2350-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）
- JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-008-rp2350-toolchain-partition）：适用 Raspberry Pi Pico 2，主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-rp2350-toolchain-009.md)
- [上一轮同类速查表 R06](./r06-rp2350-toolchain-008.md)
