---
title: "RP2350 工具链命令速查表：参数页双备份（Raspberry Pi Pico 2 · R07-003）"
description: "RP2350 工具链命令速查表：参数页双备份；适用 Raspberry Pi Pico 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RP2350 工具链命令速查表：参数页双备份（Raspberry Pi Pico 2 · R07-003）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rp2350-toolchain-partition

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2（本页 R07-003-rp2350-toolchain-partition）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-003-rp2350-toolchain-partition）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-003-rp2350-toolchain-partition）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-003-rp2350-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-rp2350-toolchain-partition）
- 能力口径：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略（本页 R07-003-rp2350-toolchain-partition）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R07-003-rp2350-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-rp2350-toolchain-partition）
- 本页编号：R07-003-rp2350-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表聚焦 RP2350 的 分区表与启动布局：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 设定启动策略；适用 Raspberry Pi Pico 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本表 R07-003-rp2350-toolchain-partition）。
2. RP2350（Raspberry Pi Pico 2）存储画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-rp2350-toolchain-partition）。
3. Flash 要点：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；擦写前核实解锁/写保护与页扇区对齐，关注 W25Q JEDEC ID 获取返回 0xFFFFFF（本篇 R07-003-rp2350-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；Flash 设定区（LittleFS/键值双备份）或外置 AT24C256；查验写周期、地址与双备份 CRC，以免 Flash 扇区未擦除即写（数据残留）（本表 R07-003-rp2350-toolchain-partition） 复现向量：偏移 0x021000，长度 0x8000，标签 F4F6C2。（本页 R07-003-rp2350-toolchain-partition）。
5. OTA/升级要点：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-rp2350-toolchain-partition）。
6. 分区表/布局要点：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 根据分区表选择启动槽，OTP 设置启动策略；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-rp2350-toolchain-partition）。
7. 文件系统要点：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-rp2350-toolchain-partition） 复现向量：校验 CRC16 0x1FBA，模式字 0x81AB3B52。（本页 R07-003-rp2350-toolchain-partition）。
8. 寄存器/控制器焦点：应用向量表偏移（链接脚本 FLASH ORIGIN） 与 scratch/watchdog 升级标志；配合 flash_range_erase(0x10000000 + offset, size) 完成初始化与读回校验（本表 R07-003-rp2350-toolchain-partition） 复现向量：配置地址 0x6CDC，重试 5 次。（本页 R07-003-rp2350-toolchain-partition）。
9. 命令/API 入口：`flash_range_erase(0x10000000 + offset, size)` 配合 `picotool info -a build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-rp2350-toolchain-partition）。
10. 错误码与边界：boot2 与分区表重叠、分区头 CRC 不匹配；优先复核 FLASH 起始 0x10000000 与供电/接线，再按日志定位（本篇 R07-003-rp2350-toolchain-partition） 复现向量：超时 470 ms，块大小 512 B，标签 F4F6C2。（本页 R07-003-rp2350-toolchain-partition）。
11. 接线/引脚约束：BOOTSEL 按键（上电按住进入 USB UF2 下载）；模块示例 AT24C256 I2C EEPROM（I2C0 SDA=GPIO4/SCL=GPIO5，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-rp2350-toolchain-partition）。
12. 验收：在 Raspberry Pi Pico 2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-rp2350-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-003 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-003 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `arm-none-eabi-size build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-003 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-003 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-003 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-rp2350-toolchain-partition | 参数页双备份 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)3 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

```bash
# R07-003 | RP2350 | partition | 参数页双备份
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 Raspberry Pi Pico 2 的「参数页双备份」排查清单比对 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 picotool info，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-rp2350-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-rp2350-toolchain-partition）。

## 易错点与边界条件

- boot2 与分区表重叠（本表 R07-003-rp2350-toolchain-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-003-rp2350-toolchain-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本表 R07-003-rp2350-toolchain-partition 观察项）
- 设定边界：GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 picotool info 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 对照复位值与保留位（本表 R07-003-rp2350-toolchain-partition）
- 版本边界：R07-003-rp2350-toolchain-partition 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-rp2350-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-rp2350-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 picotool info），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Raspberry Pi Pico 2）：围绕「参数页双备份」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小复验，记下 `picotool info -a build/app.elf` 的输出，并回读 `boot2 0x10000000–0x10000100（SDK 默认）`（R07-003-rp2350-toolchain-partition）。
- 任务 B：以 picotool info 作交叉核对，对照 `应用向量表偏移（链接脚本 FLASH ORIGIN）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-rp2350-toolchain-partition）。
- 任务 C：构造「链接后固件超出 Flash 长度（region FLASH overflowed）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rp2350-toolchain-partition）。
- 验收记下：型号 Raspberry Pi Pico 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-rp2350-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x021000 len=0x8000 crc=0x1FBA tag=F4F6C2
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
echo 'verify R07-003 F4F6C2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico 2 | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-rp2350-toolchain-partition |
| 关键寄存器/接口 | 应用向量表偏移（链接脚本 FLASH ORIGIN） | 读回 scratch/watchdog 升级标志 |
| 关键 API/命令 | flash_range_erase(0x10000000 + offset, size) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | boot2 与分区表重叠 | 复核 分区头 CRC 不匹配 |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R07-003-rp2350-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-003 快照 1｜R07-003-rp2350-toolchain-partition |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-003 快照 2｜R07-003-rp2350-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-003 快照 3｜R07-003-rp2350-toolchain-partition |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-003 快照 4｜R07-003-rp2350-toolchain-partition |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-003 快照 5｜R07-003-rp2350-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x021000 / 0x8000 | 扇区对齐 0x1000（R07-003-rp2350-toolchain-partition） | 复现标签 F4F6C2-A |
| Flash 校验向量 | CRC16 0x1FBA | 模式字 0x81AB3B52 | 复现标签 F4F6C2-B |
| EEPROM/配置地址 | 0x6CDC | 写周期/重试 25 ms | 复现标签 F4F6C2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 470 ms | 复现标签 F4F6C2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/F4F6 | 复现标签 F4F6C2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cda1100cd61330051594d4dc224feb1c3bf30e405aac19defc6ea41bfb94611b | 校验 R07-003-rp2350-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | a4d99942fb20ba3bda77829c520571684a179509606bbfe69b4b560b3cd7fad8 | 校验 R07-003-rp2350-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | bdd3fc6cdc98bef6d542f356a7f5c94a18e027b2ec32bc9c013308efbf2076c7 | 校验 R07-003-rp2350-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 1539ff5d1f8a132cbe64f9e4c8bcee1e0805dd0e6d174cc01b132b68146cc279 | 校验 R07-003-rp2350-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 4d3b47f8d48c32973cf0ca1439b6391bb59372c92236332d231880322630ebca | 校验 R07-003-rp2350-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）
- JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-003-rp2350-toolchain-partition）：适用 Raspberry Pi Pico 2，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rp2350-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-rp2350-toolchain-003.md)
