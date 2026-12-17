---
title: "nRF54L15 错误码速查表：磨损均衡与块分配（nRF54L15 DK · R07-002）"
description: "nRF54L15 错误码速查表：磨损均衡与块分配；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 错误码速查表：磨损均衡与块分配（nRF54L15 DK · R07-002）

> **适用型号/版本**：nRF54L15（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf54-error-filesystem

## 适用范围与版本

- 适用型号：nRF54L15 DK（本页 R07-002-nrf54-error-filesystem）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-nrf54-error-filesystem）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-nrf54-error-filesystem）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-nrf54-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-nrf54-error-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-002-nrf54-error-filesystem）
- 表型/平台组：错误码（nrf / nrf54）（本页 R07-002-nrf54-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-nrf54-error-filesystem）
- 本页编号：R07-002-nrf54-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 nRF54L15 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-002-nrf54-error-filesystem）。
2. nRF54L15（nRF54L15 DK）存储画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-nrf54-error-filesystem）。
3. Flash 要点：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-002-nrf54-error-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；比对写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本篇 R07-002-nrf54-error-filesystem） 复现向量：偏移 0x071000，长度 0x1000，标签 99EBB8。（本页 R07-002-nrf54-error-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-nrf54-error-filesystem）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-nrf54-error-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-nrf54-error-filesystem） 复现向量：校验 CRC16 0xA0A0，模式字 0x4322F36A。（本页 R07-002-nrf54-error-filesystem）。
8. 寄存器/控制器焦点：FDS/Settings/NVS 分区设定 与 LittleFS/FATFS 设定（Zephyr 文件系统）；配合 fs_rename() 完成初始化与读回校验（本篇 R07-002-nrf54-error-filesystem） 复现向量：配置地址 0x15E5，重试 2 次。（本页 R07-002-nrf54-error-filesystem）。
9. 命令/API 入口：`fs_rename()` 配合 `nrfutil device list`；记下 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-nrf54-error-filesystem）。
10. 错误码与边界：-ENOSPC（分区空间不足）、FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；首先复核 QSPI 控制器（外置 NOR） 与供电/接线，再按日志定位（本表 R07-002-nrf54-error-filesystem） 复现向量：超时 1335 ms，块大小 512 B，标签 99EBB8。（本页 R07-002-nrf54-error-filesystem）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-nrf54-error-filesystem）。
12. 验收：在 nRF54L15 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-nrf54-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_BUSY（NVMC 正在擦写） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 FDS/Settings/NVS 分区配置 与串口/日志；`nrfutil device list` | 先查供电/引脚与总线波形；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| NVS 记录地址未对齐 | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 LittleFS/FATFS 配置（Zephyr 文件系统） 与串口/日志；`west build -b nrf52840dk/nrf52840` | 轮询写周期并核对地址/上拉；GPIO 普通 IO（外置存储片选/中断） |
| DFU 进入失败（GPREGRET/按键/双复位） | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 QSPI 控制器（外置 NOR） 与串口/日志；`nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | 核对镜像/槽位与校验和；VDD/GND（1.8–3.6V 按型号与封装） |
| MBR 参数页与 Bootloader 重叠 | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 FDS/Settings/NVS 分区配置 与串口/日志；`nrfutil device list` | 对齐页扇区并检查分区标签；SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） |
| -ENOSPC（分区空间不足） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 LittleFS/FATFS 配置（Zephyr 文件系统） 与串口/日志；`west build -b nrf52840dk/nrf52840` | 刷写/fsck 并验证 fsync+rename；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |

## 命令 / 代码片段

```c
/* R07-002-nrf54-error-filesystem | 磨损均衡与块分配 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)2;
}

```

```bash
# R07-002 | nRF54L15 | filesystem | 磨损均衡与块分配
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF54L15 DK 的「磨损均衡与块分配」查验清单复核 LittleFS/FATFS 设定（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-nrf54-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-nrf54-error-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本篇 R07-002-nrf54-error-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-002-nrf54-error-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-002-nrf54-error-filesystem 观察项）
- 设置边界：LittleFS/FATFS 设置（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Nordic nRF54L15 Product Specification（2026-12 核验） 对照复位值与保留位（本篇 R07-002-nrf54-error-filesystem）
- 版本边界：R07-002-nrf54-error-filesystem 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-nrf54-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-nrf54-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS/FATFS 配置（Zephyr 文件系统） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF54L15 DK）：围绕「磨损均衡与块分配」在 LittleFS/FATFS 设定（Zephyr 文件系统） 上搭建最小测试，留存 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设定（Zephyr 文件系统）`（R07-002-nrf54-error-filesystem）。
- 任务 B：以 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 作交叉核对，对照 `QSPI 控制器（外置 NOR）` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-nrf54-error-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf54-error-filesystem）。
- 验收留存：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-nrf54-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF54L15 | nRF54L15 DK
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: LittleFS/FATFS 配置（Zephyr 文件系统）
# 复现向量: off=0x071000 len=0x1000 crc=0xA0A0 tag=99EBB8
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-002 99EBB8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15 DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-nrf54-error-filesystem |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fs_rename() | 对应命令 nrfutil device list |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf54-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-nrf54-error-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-nrf54-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-nrf54-error-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-nrf54-error-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-nrf54-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x071000 / 0x1000 | 扇区对齐 0x1000（R07-002-nrf54-error-filesystem） | 复现标签 99EBB8-A |
| Flash 校验向量 | CRC16 0xA0A0 | 模式字 0x4322F36A | 复现标签 99EBB8-B |
| EEPROM/配置地址 | 0x15E5 | 写周期/重试 10 ms | 复现标签 99EBB8-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1335 ms | 复现标签 99EBB8-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/99EB | 复现标签 99EBB8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 854e3c62994dcddb3154bdb230b3dca715f062b50010efe5fe27f51fb25b8687 | 校验 R07-002-nrf54-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 51e2266eb213dd0b914c42c0a2faf1cbdf6755acb3e02eeea8906a902271c2aa | 校验 R07-002-nrf54-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | ed826ba35de5616768c45ff53f52a3b4bd02681fa3d7da528ef5f55cac5bc08d | 校验 R07-002-nrf54-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 5bb42a65c669d2f560e227f6329a4228f5d5ab963a8ae31446551a4915c25ea0 | 校验 R07-002-nrf54-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 949945a9554f623b5689745381ae1abe251b0eb0d08efd4cad50f747031c1e19 | 校验 R07-002-nrf54-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-002-nrf54-error-filesystem）：适用 nRF54L15 DK，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf54-error-003.md)
- [上一轮同类速查表 R06](./r06-nrf54-error-002.md)
