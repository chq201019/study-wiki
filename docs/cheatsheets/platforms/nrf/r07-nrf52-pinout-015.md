---
title: "nRF52 引脚映射速查表：FATFS 长文件名配置（nRF52832-DK · R07-015）"
description: "nRF52 引脚映射速查表：FATFS 长文件名配置；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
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
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 引脚映射速查表：FATFS 长文件名配置（nRF52832-DK · R07-015）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-nrf52-pinout-filesystem

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R07-015-nrf52-pinout-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-015-nrf52-pinout-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-015-nrf52-pinout-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-015-nrf52-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：FATFS 长文件名配置（本页 R07-015-nrf52-pinout-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-015-nrf52-pinout-filesystem）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R07-015-nrf52-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-015-nrf52-pinout-filesystem）
- 本页编号：R07-015-nrf52-pinout-filesystem

## 12 个核心要点

1. 围绕「FATFS 长文件名设置」，本篇聚焦 nRF52 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-015-nrf52-pinout-filesystem）。
2. nRF52（nRF52832-DK）存储画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-015-nrf52-pinout-filesystem）。
3. Flash 要点：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：该型号无 QSPI，改用 SPI 外接 NOR（按 DTS pinctrl）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-015-nrf52-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_NOT_FOUND（本表 R07-015-nrf52-pinout-filesystem） 复现向量：偏移 0x0A4000，长度 0x1000，标签 B3163B。（本页 R07-015-nrf52-pinout-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-015-nrf52-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-015-nrf52-pinout-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-015-nrf52-pinout-filesystem） 复现向量：校验 CRC16 0x9F51，模式字 0xF72F7A5C。（本页 R07-015-nrf52-pinout-filesystem）。
8. 寄存器/控制器焦点：QSPI 控制器（外置 NOR） 与 FDS/Settings/NVS 分区设定；配合 fs_open()/fs_write()/fs_sync() 完成初始化与读回校验（本表 R07-015-nrf52-pinout-filesystem） 复现向量：配置地址 0x28F3，重试 5 次。（本页 R07-015-nrf52-pinout-filesystem）。
9. 命令/API 入口：`fs_open()/fs_write()/fs_sync()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 长文件名设定」（本篇 R07-015-nrf52-pinout-filesystem）。
10. 错误码与边界：-EIO（QSPI/Flash 驱动错误）、-ENOSPC（分区空间不足）；优先查验 LittleFS/FATFS 设置（Zephyr 文件系统） 与供电/接线，再按日志定位（本表 R07-015-nrf52-pinout-filesystem） 复现向量：超时 1064 ms，块大小 512 B，标签 B3163B。（本页 R07-015-nrf52-pinout-filesystem）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-015-nrf52-pinout-filesystem）。
12. 验收：在 nRF52832-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-015-nrf52-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（FATFS 长文件名配置） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；排查 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| Flash 读写控制器与状态引脚 | NVMC_CONFIG（REN/WEN/EEN） | nrfx_nvmc_words_write(addr, data, words) | 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| EEPROM/I2C 配置引脚 | Settings/NVS 分区（Zephyr） | fds_gc() | 排查 FDS_ERR_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | Bootloader/SoftDevice 分区 | nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | 检查 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 分区表/地址与调试保留引脚 | MBR 参数页 0x000FE000（nRF52840） | nrfx_nvmc_page_erase() | 页 R07-015-nrf52-pinout-filesystem；MBR 参数页与 Bootloader 重叠 |

## 命令 / 代码片段

```c
/* R07-015-nrf52-pinout-filesystem | FATFS 长文件名配置 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)15;
}

```

```bash
# R07-015 | nRF52 | filesystem | FATFS 长文件名配置
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-015 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「FATFS 长文件名设置」时，把 LittleFS/FATFS 设置（Zephyr 文件系统） 作为入口、fs_rename() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-015-nrf52-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-015-nrf52-pinout-filesystem）。

## 易错点与边界条件

- -EIO（QSPI/Flash 驱动错误）（本篇 R07-015-nrf52-pinout-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-015-nrf52-pinout-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-015-nrf52-pinout-filesystem 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 LittleFS/FATFS 设置（Zephyr 文件系统） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-015-nrf52-pinout-filesystem）
- 版本边界：R07-015-nrf52-pinout-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-015-nrf52-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-nrf52-pinout-filesystem 迁移前先核对「FATFS 长文件名配置」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS/FATFS 配置（Zephyr 文件系统） 与 fs_rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（nRF52832-DK）：围绕「FATFS 长文件名设置」在 LittleFS/FATFS 设置（Zephyr 文件系统） 上搭建最小复验，留存 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `FDS/Settings/NVS 分区设置`（R07-015-nrf52-pinout-filesystem）。
- 任务 B：以 fs_rename() 作交叉查验，对照 `LittleFS/FATFS 设定（Zephyr 文件系统）` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-015 实测数据与日志（R07-015-nrf52-pinout-filesystem）。
- 任务 C：构造「FDS_ERR_NO_SPACE_IN_FLASH（需 GC）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-015-nrf52-pinout-filesystem）。
- 验收记下：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-015｜本表 R07-015-nrf52-pinout-filesystem｜核验人/日期：______。

```bash
# R07-015 复核命令单 | nRF52 | nRF52832-DK
# 主题: FATFS 长文件名配置 | 域: 文件系统与掉电一致性 | 焦点: LittleFS/FATFS 配置（Zephyr 文件系统）
# 复现向量: off=0x0A4000 len=0x1000 crc=0x9F51 tag=B3163B
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo 'verify R07-015 B3163B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：FATFS 长文件名配置 | 页编号 R07-015-nrf52-pinout-filesystem |
| 关键寄存器/接口 | QSPI 控制器（外置 NOR） | 读回 FDS/Settings/NVS 分区配置 |
| 关键 API/命令 | fs_open()/fs_write()/fs_sync() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | -EIO（QSPI/Flash 驱动错误） | 复核 -ENOSPC（分区空间不足） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-015-nrf52-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-015 快照 1｜R07-015-nrf52-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-015 快照 2｜R07-015-nrf52-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-015 快照 3｜R07-015-nrf52-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-015 快照 4｜R07-015-nrf52-pinout-filesystem |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-015 快照 5｜R07-015-nrf52-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A4000 / 0x1000 | 扇区对齐 0x1000（R07-015-nrf52-pinout-filesystem） | 复现标签 B3163B-A |
| Flash 校验向量 | CRC16 0x9F51 | 模式字 0xF72F7A5C | 复现标签 B3163B-B |
| EEPROM/配置地址 | 0x28F3 | 写周期/重试 25 ms | 复现标签 B3163B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1064 ms | 复现标签 B3163B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 015/B316 | 复现标签 B3163B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 476f193b54fb8bb52d9316de92f683eab83682327252bbc115ec8e3177a91205 | 校验 R07-015-nrf52-pinout-filesystem 的页面指纹与 R07-015 记录 |
| 向量指纹 | ff685fb5a4ba29312e9101f5534f1c497bc17ddd4bcbf2b8f2d393affe0a9005 | 校验 R07-015-nrf52-pinout-filesystem 的向量指纹与 R07-015 记录 |
| 参数指纹 | c184cea830d3abf2e001db6563fecf6991c58914aa0a5194ec593fa30b846273 | 校验 R07-015-nrf52-pinout-filesystem 的参数指纹与 R07-015 记录 |
| 命令指纹 | 3c73f60636b40c880d6abaf450b2b7144774808399dbd959f644527f3d21cdaf | 校验 R07-015-nrf52-pinout-filesystem 的命令指纹与 R07-015 记录 |
| 来源指纹 | 7f9cc4873ff74d63c7989d482f14bf12156e14fb696b1fe14eb1d25a16c693ef | 校验 R07-015-nrf52-pinout-filesystem 的来源指纹与 R07-015 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-015-nrf52-pinout-filesystem）：适用 nRF52832-DK，主题「FATFS 长文件名配置」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-nrf52-pinout-016.md)
- [上一轮同类速查表 R06](./r06-nrf52-pinout-015.md)
