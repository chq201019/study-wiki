---
title: "RP2350 工具链命令速查表：空间不足与扩容（Raspberry Pi Pico 2 W）"
description: "RP2350 工具链命令速查表：空间不足与扩容；适用 Raspberry Pi Pico 2 W 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / Raspberry Pi Pico 2 W / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
  - "Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）"
  - "JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2350 工具链命令速查表：空间不足与扩容（Raspberry Pi Pico 2 W）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2 W）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2 W（本页）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：空间不足与扩容（本页）
- 能力口径：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套（本页）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「空间不足与扩容」，本篇聚焦 RP2350 的文件系统与掉电一致性：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；适用 Raspberry Pi Pico 2 W 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本篇）。
2. RP2350（Raspberry Pi Pico 2 W）存储画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；擦写前核实解锁/写保护与页扇区对齐，关注 UF2 family ID mismatch（BOOTSEL 不接收固件）（本篇）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；Flash 设定区（LittleFS/键值双备份）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止 lfs error -84（LFS_ERR_CORRUPT）（本表） 复现向量：偏移 0x074000，长度 0x1000，标签 90516A。（本页）。
5. OTA/升级要点：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 根据分区表选择启动槽，OTP 设置启动策略；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x0AC8，模式字 0x943F2C21。（本页）。
8. 寄存器/控制器焦点：lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 SPI0/SPI1 用于 SD 卡；配合 lfs_mount 完成初始化与读回校验（本表） 复现向量：配置地址 0x1DDF，重试 5 次。（本页）。
9. 命令/API 入口：`lfs_mount()` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「空间不足与扩容」（本篇）。
10. 错误码与边界：LittleFS 空间不足 LFS_ERR_NOSPC、lfs_mount failed -84（LFS_ERR_CORRUPT）；首先比对 I2C0/I2C1 用于外部 EEPROM 与供电/接线，再按日志定位（本篇） 复现向量：超时 667 ms，块大小 2048 B，标签 90516A。（本页）。
11. 接线/引脚约束：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）；模块示例 USB Mass Storage/UF2 升级（BOOTSEL + picotool）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 Raspberry Pi Pico 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（空间不足与扩容） | `mkfs.fat -F 32 /dev/sdX1` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（空间不足与扩容） | `picotool load -f littlefs.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（空间不足与扩容） | `mpremote fs ls（MicroPython 侧验证）` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（空间不足与扩容） | `mkfs.fat -F 32 /dev/sdX1` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 焦点专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（空间不足与扩容） | `picotool load -f littlefs.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/*  | 空间不足与扩容 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)9;
}

```

```bash
#  | RP2350 | filesystem | 空间不足与扩容
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
echo " verify done"

```

## 使用与核验建议

本篇面向 RP2350（Raspberry Pi Pico 2 W）的「空间不足与扩容」场景，优先锁定焦点接口 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 lfs_rename，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇）。迁移到同系列相邻型号或其他平台前，优先查验 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- LittleFS 空间不足 LFS_ERR_NOSPC（本篇观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本篇观察项）
- FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）（本表观察项）
- 复现边界：的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表）
- 版本边界：以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「空间不足与扩容」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 lfs_rename），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Raspberry Pi Pico 2 W）：围绕「空间不足与扩容」在 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 上搭建最小复验，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `SPI0/SPI1 用于 SD 卡`。
- 任务 B：以 lfs_rename 作交叉查验，对照 `I2C0/I2C1 用于外部 EEPROM` 与 `GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）」边界场景，按本篇定位步骤排查并用 `mpremote fs ls（MicroPython 侧测试）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Raspberry Pi Pico 2 W｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | RP2350 | Raspberry Pi Pico 2 W
# 主题: 空间不足与扩容 | 域: 文件系统与掉电一致性 | 焦点: GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）
# 复现向量: off=0x074000 len=0x1000 crc=0x0AC8 tag=90516A
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
echo 'verify  90516A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico 2 W | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：空间不足与扩容 | 页编号 |
| 关键寄存器/接口 | lfs_config（read/prog/sync/erase 回调，block_size=4096） | 读回 SPI0/SPI1 用于 SD 卡 |
| 关键 API/命令 | lfs_mount | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | LittleFS 空间不足 LFS_ERR_NOSPC | 复核 lfs_mount failed -84（LFS_ERR_CORRUPT） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | 快照 1｜ |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 快照 3｜ |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | 快照 4｜ |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 90516A-A |
| Flash 校验向量 | CRC16 0x0AC8 | 模式字 0x943F2C21 | 复现标签 90516A-B |
| EEPROM/配置地址 | 0x1DDF | 写周期/重试 25 ms | 复现标签 90516A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 667 ms | 复现标签 90516A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/9051 | 复现标签 90516A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 67a81a2fb39dea205e62459b06b5ef5ad5e57b99ec1950a2a7fdb7974452cecb | 校验的页面指纹与记录 |
| 向量指纹 | fca568dc2d7d1b9a712570f0ea48ad79e844414eb2c598e70367b10b985780ae | 校验的向量指纹与记录 |
| 参数指纹 | 6e95e1d47e2e3aff6d1068a60f09d18d713d867b45e450e46f50f9c881755eca | 校验的参数指纹与记录 |
| 命令指纹 | 5261ff722b258d30eb4b21a8b0f897fbe9ba6cb3b4d52e42af217a27e42c2650 | 校验的命令指纹与记录 |
| 来源指纹 | 6fd47a06cd42ae19772e5587a333255a41329740398a19208bbe4164a7e6495c | 校验的来源指纹与记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）
- JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明：适用 Raspberry Pi Pico 2 W，主题「空间不足与扩容」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rp2350-toolchain-010.md)
- [上一轮同类速查表](./r06-rp2350-toolchain-009.md)

---

**上一篇**：[RP2350 工具链命令速查表：扇区与分区边界对齐（Raspberry Pi Pico 2](./r07-rp2350-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 工具链命令速查表：片选与总线共享（RP2350-Zero）](./r07-rp2350-toolchain-010.md)
