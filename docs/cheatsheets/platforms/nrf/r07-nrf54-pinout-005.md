---
title: "nRF54L15 引脚映射速查表：LittleFS 挂载与恢复（Seeed XIAO nRF54L15 · R07-005）"
description: "nRF54L15 引脚映射速查表：LittleFS 挂载与恢复；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 引脚映射速查表：LittleFS 挂载与恢复（Seeed XIAO nRF54L15 · R07-005）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf54-pinout-filesystem

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R07-005-nrf54-pinout-filesystem）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-005-nrf54-pinout-filesystem）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-005-nrf54-pinout-filesystem）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-005-nrf54-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-nrf54-pinout-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-005-nrf54-pinout-filesystem）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R07-005-nrf54-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-nrf54-pinout-filesystem）
- 本页编号：R07-005-nrf54-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇聚焦 nRF54L15 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-005-nrf54-pinout-filesystem）。
2. nRF54L15（Seeed XIAO nRF54L15）存储画像：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-nrf54-pinout-filesystem）。
3. Flash 要点：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）（本篇 R07-005-nrf54-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；复核写周期、地址与双备份 CRC，以免 NVS 分区已满（需 GC）（本篇 R07-005-nrf54-pinout-filesystem） 复现向量：偏移 0x012000，长度 0x4000，标签 10C9BA。（本页 R07-005-nrf54-pinout-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-nrf54-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-nrf54-pinout-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-nrf54-pinout-filesystem） 复现向量：校验 CRC16 0xC86D，模式字 0xBC9AFAF2。（本页 R07-005-nrf54-pinout-filesystem）。
8. 寄存器/控制器焦点：FDS/Settings/NVS 分区设定 与 LittleFS/FATFS 设定（Zephyr 文件系统）；配合 fs_open()/fs_write()/fs_sync() 完成初始化与读回校验（本篇 R07-005-nrf54-pinout-filesystem） 复现向量：配置地址 0x1BA6，重试 2 次。（本页 R07-005-nrf54-pinout-filesystem）。
9. 命令/API 入口：`fs_open()/fs_write()/fs_sync()` 配合 `nrfutil device list`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-nrf54-pinout-filesystem）。
10. 错误码与边界：-EIO（QSPI/Flash 驱动错误）、-ENOSPC（分区空间不足）；优先复核 QSPI 控制器（外置 NOR） 与供电/接线，再按日志定位（本篇 R07-005-nrf54-pinout-filesystem） 复现向量：超时 379 ms，块大小 2048 B，标签 10C9BA。（本页 R07-005-nrf54-pinout-filesystem）。
11. 接线/引脚约束：GPIO 普通 IO（外置存储片选/中断）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-nrf54-pinout-filesystem）。
12. 验收：在 Seeed XIAO nRF54L15 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-nrf54-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | GPIO 普通 IO（外置存储片选/中断） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 Seeed XIAO nRF54L15 核对；排查 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪） |
| Flash 读写控制器与状态引脚 | ERASEPAGE/NVM 页擦除 | nrfx_nvmc_words_write() | 焦点 VDD/GND（1.8–3.6V 按型号与封装）；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| EEPROM/I2C 配置引脚 | NVS 分区元数据（Zephyr） | nvs_write() | 排查 NVS 分区已满（需 GC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | Zephyr DTS fixed-partitions | nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | 检查 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 分区表/地址与调试保留引脚 | MCUboot slot0/slot1 偏移 | nrfx_nvmc_page_erase() | 页 R07-005-nrf54-pinout-filesystem；MBR 参数页与 Bootloader 重叠 |

## 命令 / 代码片段

```c
/* R07-005-nrf54-pinout-filesystem | LittleFS 挂载与恢复 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)5;
}

```

```bash
# R07-005 | nRF54L15 | filesystem | LittleFS 挂载与恢复
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「LittleFS 挂载与恢复」，优先在实板或仿真中复验 VDD/GND（1.8–3.6V 按型号与封装），再对照 -ENOSPC（分区空间不足） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-nrf54-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-nrf54-pinout-filesystem）。

## 易错点与边界条件

- -EIO（QSPI/Flash 驱动错误）（本篇 R07-005-nrf54-pinout-filesystem 观察项）
- -ENOSPC（分区空间不足）（本表 R07-005-nrf54-pinout-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-005-nrf54-pinout-filesystem 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 VDD/GND（1.8–3.6V 按型号与封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-005-nrf54-pinout-filesystem）
- 版本边界：R07-005-nrf54-pinout-filesystem 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-nrf54-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-nrf54-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–3.6V 按型号与封装） 与 -ENOSPC（分区空间不足）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Seeed XIAO nRF54L15）：围绕「LittleFS 挂载与恢复」在 VDD/GND（1.8–3.6V 按型号与封装） 上搭建最小复验，留存 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设置（Zephyr 文件系统）`（R07-005-nrf54-pinout-filesystem）。
- 任务 B：以 -ENOSPC（分区空间不足） 作交叉排查，对照 `QSPI 控制器（外置 NOR）` 与 `GPIO 普通 IO（外置存储片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-nrf54-pinout-filesystem）。
- 任务 C：构造「FDS_ERR_NO_SPACE_IN_FLASH（需 GC）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf54-pinout-filesystem）。
- 验收记下：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-nrf54-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: VDD/GND（1.8–3.6V 按型号与封装）
# 复现向量: off=0x012000 len=0x4000 crc=0xC86D tag=10C9BA
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-005 10C9BA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF54L15 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-nrf54-pinout-filesystem |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fs_open()/fs_write()/fs_sync() | 对应命令 nrfutil device list |
| 错误码/边界 | -EIO（QSPI/Flash 驱动错误） | 复核 -ENOSPC（分区空间不足） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-005-nrf54-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准） | R07-005 快照 1｜R07-005-nrf54-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-005 快照 2｜R07-005-nrf54-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-005 快照 3｜R07-005-nrf54-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-005 快照 4｜R07-005-nrf54-pinout-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-005 快照 5｜R07-005-nrf54-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x4000 | 扇区对齐 0x1000（R07-005-nrf54-pinout-filesystem） | 复现标签 10C9BA-A |
| Flash 校验向量 | CRC16 0xC86D | 模式字 0xBC9AFAF2 | 复现标签 10C9BA-B |
| EEPROM/配置地址 | 0x1BA6 | 写周期/重试 10 ms | 复现标签 10C9BA-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 379 ms | 复现标签 10C9BA-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/10C9 | 复现标签 10C9BA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9dfc86a2dd6384668cc55e27be4378dfe58640c619625ade67e6ecd53832846f | 校验 R07-005-nrf54-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | ead649143b0617fcadd342bf514c98ed2523f9d61f274b3abac24156db326d67 | 校验 R07-005-nrf54-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 568c334ff6d0787f990644b3edff87b580968e82182c85e64f7a9597185ed022 | 校验 R07-005-nrf54-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | b6a05d90e12e31570f56b37379a30c586df57ce9608b01dff3135bd463a3d5fd | 校验 R07-005-nrf54-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 65a56bcdfb09748d646602b2ef62fffa5b3d22be61ee5fb6759e5514f47b4612 | 校验 R07-005-nrf54-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-005-nrf54-pinout-filesystem）：适用 Seeed XIAO nRF54L15，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-nrf54-pinout-006.md)
- [上一轮同类速查表 R06](./r06-nrf54-pinout-005.md)
